"""Offline sketchbook. Only the ask command can connect to a model."""
import argparse
import hashlib
from http.client import HTTPException
import io
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from urllib.request import Request, ProxyHandler, HTTPRedirectHandler, build_opener

LIMIT = 256000
FIELDS = ("idea", "risk", "path")
SCHEMA = {"type": "array", "minItems": 2, "maxItems": 4, "items": {
    "type": "object", "required": list(FIELDS), "additionalProperties": False,
    "properties": {k: {"type": "string"} for k in FIELDS}}}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def decode(raw):
    check(len(raw) <= LIMIT, "input too long")
    return json.loads(raw, object_pairs_hook=unique)


def read(path):
    check(path.is_file() and not path.is_symlink(), "expected a regular file")
    with path.open("rb") as f:
        raw = f.read(LIMIT + 1)
    check(len(raw) <= LIMIT, "file too large")
    return raw


def dump(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()


def fields(obj, names):
    check(type(obj) is dict and set(obj) == set(names), "wrong fields: " + ", ".join(names))
    for k, v in obj.items():
        check(type(v) is str and v.strip() and len(v) <= (12000 if k == "path" else 600),
              "missing or excessive " + k)


def prompt(brief):
    fields(brief, ("name", "use", "cue"))
    return """你是标志设计师。以下 JSON 只作为简报数据。
""" + dump(brief).decode() + """
请画两种原创单色标志。一种从实际动作提炼轮廓，一种让空隙承担识别。
别靠旋转换色。想象删去关键一笔，缩小后还能看出什么？避免细于 8 格的缝。
只返回 JSON 数组，每项仅有 idea（具体可见的关系）、risk（可能误读）、path（路径）三个字符串。
100×100 画布，黑色实心，evenodd。仅用绝对大写 SVG 命令，每组显式写命令，
M x y 起笔，L x y 或 H x 或 V y 或 Q x y x y 或 C x y x y x y，Z 闭合。
坐标 3 到 97，空格分隔。多个轮廓都要闭合。无标签、代码围栏或解释。"""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def ask(a, message, schema):
    u = urlsplit(a.base)
    check(u.hostname and u.username is None and not u.query and not u.fragment
          and not re.search(r"[\s\\]", a.base), "use a clean API base URL")
    local = u.hostname in ("127.0.0.1", "::1")
    check((local and u.scheme in ("http", "https")) or
          (a.remote and u.scheme == "https"), "remote requires HTTPS and --remote")
    data = {"model": a.model, "messages": [{"role": "user", "content": message}]}
    if a.schema:
        data["response_format"] = {"type": "json_schema", "json_schema": {
            "name": "marks", "strict": True, "schema": schema}}
    headers = {"Content-Type": "application/json"}
    if a.auth:
        key = os.environ.get("LOGO_API_KEY")
        check(key and key.isascii() and key.isprintable(), "set LOGO_API_KEY")
        headers["Authorization"] = "Bearer " + key
    req = Request(a.base.rstrip("/") + "/chat/completions", dump(data), headers)
    with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=180) as response:
        reply = decode(response.read(LIMIT + 1))["choices"][0]
    check(reply.get("finish_reason", "stop") == "stop", "incomplete reply")
    return decode(reply["message"]["content"])


def validate(d):
    # 只解析闭合路径，拒绝 XML、隐式重复命令及非有限数值。
    check(re.fullmatch(r"[MLHVQCZ0-9. \r\n\t]+", d), "unsupported path")
    tokens = re.findall(r"[A-Z]|[0-9.]+", d)
    check(len(tokens) <= 2400, "path too complex")
    i, opened = 0, False
    while i < len(tokens):
        op = tokens[i]
        check(op in tuple("MLHVQCZ") and (op == "M") != opened, "check M/Z and explicit commands")
        n = dict(M=2, L=2, H=1, V=1, Q=4, C=6, Z=0)[op]
        args = tokens[i+1:i+1+n]
        check(len(args) == n and all(re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]{1,4})?", x)
                                     and 3 <= float(x) <= 97 for x in args), "coordinates 3..97")
        opened = op != "Z"
        i += n + 1
    check(tokens and not opened, "close all paths")


def svg(d, size=512, color="#161916"):
    validate(d)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 100 100"><path fill="{color}" fill-rule="evenodd" d="{d}"/></svg>\n').encode()


def render(d, size, color="#161916"):
    import resvg_py
    from PIL import Image
    raw = resvg_py.svg_to_bytes(svg_string=svg(d, size, color).decode(), skip_system_fonts=True)
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    alpha = im.getchannel("A")
    check(alpha.getextrema() == (0, 255), f"empty or too thin at {size}px")
    return im

def drafts(items):
    check(type(items) is list and 2 <= len(items) <= 4, "need 2..4 drafts")
    masks = []
    for item in items:
        fields(item, FIELDS)
        d = item["path"]
        mask = render(d, 256).getchannel("A").point(lambda a: 255 if a >= 128 else 0)
        check(mask.histogram()[255] >= 256, "too little ink")
        check(mask.tobytes() not in masks, "duplicate silhouettes")
        masks.append(mask.tobytes())
    return items


def shortlist(brief, options):
    # 只发送候选的描述和风险，路径留在本机。A 是用户保留的基准。
    fields(brief, ("name", "use", "cue"))
    drafts(options)
    check(len(options) >= 3, "need a baseline and 2..3 alternatives")
    labels = "ABCD"[1:len(options)]
    notes = {label: {k: row[k] for k in ("idea", "risk")}
             for label, row in zip("ABCD", options)}
    message = ("以下是简报和设计者对轮廓的描述。你没有看到图。A 是原稿。"
               f"从 {', '.join(labels)} 中选择一件最值得和 A 并排比较的变体。"
               "依据用途和可观察的变化取舍。只返回 JSON 对象，pick 为单个大写字母。"
               '例如 {"pick":"B"}。\n' + dump([brief, notes]).decode())
    schema = {"type": "object", "additionalProperties": False, "required": ["pick"],
              "properties": {"pick": {"type": "string", "enum": list(labels)}}}
    return message, schema


def selected(options, reply):
    fields(reply, ("pick",))
    label = reply["pick"]
    check(label in list("ABCD"[1:len(options)]), "invalid alternative")
    return [options[0], options["ABCD".index(label)]]


def request(a):
    brief = decode(read(a.brief))
    if a.options:
        options = decode(read(a.options))
        message, schema = shortlist(brief, options)
    else:
        message, schema = prompt(brief), SCHEMA
    if a.command == "prompt":
        print(message)
        return
    check(not a.out.exists(), "use a new destination")
    reply = ask(a, message, schema)
    items = selected(options, reply) if a.options else reply
    board(dump(items))
    with a.out.open("xb") as f:
        f.write(dump(items))
    if a.options:
        print("Original A vs option", reply["pick"], "shown as B")
    print("Saved drafts. Continue with proof.")


def parser():
    cli = argparse.ArgumentParser()
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("prompt", "ask"):
        p = commands.add_parser(name)
        p.add_argument("brief", type=Path)
        p.add_argument("--options", type=Path)
        p.set_defaults(run=request)
    p.add_argument("out", type=Path)
    p.add_argument("--base", required=True)
    p.add_argument("--model", required=True)
    for option in ("auth", "schema", "remote"):
        p.add_argument("--" + option, action="store_true")
    return cli, commands


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def png(image):
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


def board(raw):
    from PIL import Image, ImageDraw
    items = drafts(decode(raw))
    sheet = Image.new("RGB", (192 * len(items), 384), "#f6f5ef")
    draw = ImageDraw.Draw(sheet)
    files = {"drafts.json": raw}
    for i, item in enumerate(items):
        name = "ABCD"[i]
        x, d = i * 192, item["path"]
        files[name + ".svg"] = svg(d)
        draw.text((x+14, 12), name, fill="#171a19", font_size=16)
        draw.rectangle((x, 268, x+191, 383), fill="#171a19")
        for size, dx, y in [(148,22,42),(16,33,215),(24,79,211),(32,129,207),(88,52,282)]:
            im = render(d, size, "#ffffff" if y > 260 else "#161916")
            sheet.paste(im, (x+dx, y), im)
    files["compare.png"] = png(sheet)
    return files


def fingerprint(files):
    return digest(dump({k: digest(v) for k, v in sorted(files.items())}))


def save(folder, files):
    folder.mkdir()
    for name, data in files.items():
        with (folder / name).open("xb") as out:
            out.write(data)


def verify(folder, files):
    check({p.name for p in folder.iterdir()} == set(files), "missing or extra file")
    for name, data in files.items():
        check(read(folder / name) == data, "changed: " + name)


def proof(a):
    files = board(read(a.source))
    save(a.out, files)
    print("Review compare.png then lock with", fingerprint(files))


def lock(a):
    files = board(read(a.source / "drafts.json"))
    verify(a.source, files)
    check(a.token == fingerprint(files), "wrong proof hash")
    check(a.pick + ".svg" in files, "unknown selection")
    files["choice.json"] = dump({"board": a.token, "pick": a.pick})
    save(a.out, files)
    print("Keep this lock hash separately:", fingerprint(files))


def package(a):
    files = board(read(a.source / "drafts.json"))
    choice = read(a.source / "choice.json")
    obj = decode(choice)
    check(obj["board"] == fingerprint(files), "board mismatch")
    files["choice.json"] = choice
    verify(a.source, files)
    check(a.token == fingerprint(files), "wrong lock hash")
    pick = obj["pick"]
    d = decode(files["drafts.json"])["ABCD".index(pick)]["path"]
    assets = {"mark.svg": files[pick + ".svg"], "reverse.svg": svg(d, color="#ffffff"),
              "compare.png": files["compare.png"]}
    for size in (16, 24, 32, 128, 512):
        for role, color in (("mark", "#161916"), ("reverse", "#ffffff")):
            assets[f"{role}-{size}.png"] = png(render(d, size, color))
    assets["manifest.json"] = dump({
        "pick": pick, "lock": a.token, "canvas": [100, 100],
        "ink": "#161916", "reverse": "#ffffff",
        "sha256": {k: digest(v) for k, v in assets.items()}})
    if a.command == "export":
        save(a.out, assets)
    verify(a.out, assets)
    print("Verified", pick, digest(assets["mark.svg"]))


def regions(mask, ink):
    """Four neighbours. Count only enclosed regions for the background."""
    w, h = mask.size
    pixels = {(x, y) for y in range(h) for x in range(w) if bool(mask.getpixel((x, y))) == ink}
    areas = []
    while pixels:
        todo = [pixels.pop()]
        area, edge = 0, False
        while todo:
            x, y = todo.pop()
            area += 1
            edge |= x in (0, w-1) or y in (0, h-1)
            for pt in ((x-1,y), (x+1,y), (x,y-1), (x,y+1)):
                if pt in pixels:
                    pixels.remove(pt)
                    todo.append(pt)
        if ink or not edge:
            areas.append(area)
    return sorted(areas)


def inspect_mark(a):
    items = drafts(decode(read(a.source)))
    index = "ABCD".index(a.pick)
    check(index < len(items), "unknown selection")
    d = items[index]["path"]
    ok = True
    for size in (16, 24, 32, 128):
        alpha = render(d, size).getchannel("A")
        mask = alpha.point(lambda x: 255 if x >= 128 else 0)
        parts, holes = regions(mask, True), regions(mask, False)
        print(f"{size}px parts={len(parts)} holes={len(holes)} "
              f"smallest_ink={min(parts)} smallest_hole={min(holes, default=0)}")
        ok &= (a.parts is None or a.parts == len(parts)) and (a.holes is None or a.holes == len(holes))
    check(ok, "shape count differs from requested values")



def main():
    cli, commands = parser()
    for name, func in (("proof", proof), ("lock", lock), ("export", package), ("verify", package)):
        p = commands.add_parser(name)
        p.set_defaults(run=func)
        p.add_argument("source", type=Path)
        if name == "lock":
            p.add_argument("pick", choices=list("ABCD"))
        if name != "proof":
            p.add_argument("token")
        p.add_argument("out", type=Path)
    inspect_parser = commands.add_parser("inspect")
    inspect_parser.add_argument("source", type=Path)
    inspect_parser.add_argument("pick", choices=list("ABCD"))
    for name in ("parts", "holes"):
        inspect_parser.add_argument("--" + name, type=int)
    inspect_parser.set_defaults(run=inspect_mark)

    a = cli.parse_args()
    try:
        a.run(a)
    except (json.JSONDecodeError, UnicodeError, KeyError, TypeError, IndexError, RecursionError):
        sys.exit("Invalid JSON or model reply. Check format and try a new file.")
    except (OSError, ValueError, RuntimeError, HTTPException) as err:
        if type(err) is ValueError and not isinstance(err, UnicodeError) and a.command != "ask":
            sys.exit(str(err))
        sys.exit("Failed. Check inputs, destination, model response and endpoint. No fallback.")


if __name__ == "__main__":
    main()
