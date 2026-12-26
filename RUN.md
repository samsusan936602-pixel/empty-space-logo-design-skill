# 本机运行 · Run locally

[中文图解](README.md) · [English tutorial](README.en.md) · [更多中文命令](skills/empty-space-logo-design/references/studio.md)

## 免安装 / No installation

打开本地 studio.html。它和 CLI 都读 UTF-8 JSON，简报含 name、use、cue。画稿为 2–4 项数组，每项只含 idea、risk、path。文字字段非空，各至多 600 字。路径为 100 格单色偶奇填充，每段 M 开始 Z 结束，显式大写 M L H V Q C Z，坐标 3–97，至多四位小数，空格分隔。每稿路径至多 12000 字符、2400 个指令与数字，文件至多 256000 字节。见[可直接粘贴的例子](examples/relay/drafts.json)。

Open studio.html locally. Both tools use UTF-8 JSON. A brief contains name, use and cue. Supply 2–4 draft objects with exactly idea, risk and path. Text fields must be nonempty, up to 600 characters each. Use solid even-odd fill on a 100-unit square. Start each contour with M and close with Z. Repeat uppercase M L H V Q C Z explicitly. Space-separated coordinates from 3 to 97, up to four decimal places. Limit each path to 12000 characters and 2400 commands and numbers combined. File limit 256000 bytes. [Pasteable example](examples/relay/drafts.json).

## PowerShell · Python 3.12

从解压后的根目录开始。首次安装可能联网。离线安装在 install 后加 --no-index --find-links WHEELS，预先备好平台对应的两个包。后面回放不需要模型。

Run from the extracted root. Installation may use the network. For offline installation add --no-index --find-links WHEELS after install with compatible wheels ready. Replay needs no model.

~~~powershell
python -m venv .venv
$py = '.venv/Scripts/python.exe'
& $py -m pip install -r requirements.txt
$t = 'skills/empty-space-logo-design/scripts/logo.py'
$x = 'examples/relay'
& $py -B -m unittest discover -s tests -v
& $py $t proof "$x/options.json" board
~~~

打开 board/compare.png，按原尺寸看。练习选 B。按提示分别粘贴 proof 和 lock 输出末尾的 64 位值。实际项目用自己的数组和看过的字母。

Open board/compare.png at actual size. For this exercise choose B. Paste the final 64 characters from proof and then lock when prompted. For real work substitute your reviewed array and letter.

~~~powershell
$proof = Read-Host 'proof hash'
& $py $t lock board B $proof locked
$key = Read-Host 'lock hash'
& $py $t export locked $key kit
& $py $t verify locked $key kit
~~~

看到 Verified B 后检查 kit 内的正反 SVG、10 张透明 PNG、对照图和清单。单独保管 lock 值。每次使用新目标名。网页锁定仅在页面有效。若校验失败，核对选稿、换行与版本，从未改动的草稿重新校样。不要覆盖上一轮。

After Verified B inspect both SVGs, ten transparent PNGs, the sheet and manifest in kit. Keep the lock value separately. Use fresh destinations every time. Browser locks last only for that page. On mismatch check selection, line endings and versions. Rebuild from unchanged drafts. This detects mistakes and cannot prove authorship.

## 自选模型 / Bring your model

先用 prompt 检查将分享的内容。下面假设已有可信本地服务，请换成实际端口和模型名。测试使用 llama.cpp、Qwen3-4B Q4_K_M、关闭思考输出。只有 ask 联系端点。无需服务时跳过 ask，用 examples/relay/drafts.json 代替 mine.json。

Preview the prompt. Substitute your running server’s port and model ID. Tested with llama.cpp and Qwen3-4B Q4_K_M with reasoning output disabled. Only ask contacts the endpoint. Without a server skip ask and substitute examples/relay/drafts.json for mine.json.

~~~powershell
& $py $t prompt "$x/brief.json" --options "$x/options.json"
& $py $t ask "$x/brief.json" mine.json --options "$x/options.json" --base http://127.0.0.1:8080/v1 --model qwen3-logo --schema
& $py $t proof mine.json myboard
~~~

--options 接受 3–4 稿，发送简报及构思和风险，保留路径。命令行记下原字母，返回数组把原稿 A 与入选稿排成 A/B。网页保留原编号。去掉两条命令的 --options 及其文件参数可直接让模型画，业务输入只有简报。CLI 提示为中文。模型可能失败或另选，检查 myboard 后用新目录重复锁定和导出。

With --options use 3–4 drafts. Only the brief, ideas and risks go with the selection instructions. Paths stay local. Record the original letter printed by the CLI. The shortlist becomes A/B while the browser keeps original letters. Remove --options and its file from both commands to request new paths from just the brief. CLI prompts are Chinese. Results vary. Review myboard and repeat lock and export with new destinations.

- 非流式 POST 到 base 后的 /chat/completions，读取 choices[0].message.content。服务不支持 JSON Schema 时去掉 --schema。输出须为纯 JSON。超时或非法回复先检查服务和格式，改用聊天手动交换或重画。
- Use a non-streaming POST to /chat/completions under the base. Return plain JSON text in choices[0].message.content. Omit --schema if unsupported. For timeouts or invalid output check server and format, then switch to chat or redraw.
- 回环用 127.0.0.1 或 ::1。远程需 HTTPS 与 --remote。仅 --auth 读取 LOGO_API_KEY，由本机秘密管理器注入。勿写入命令、文件或网址。检查费用、转发和保留政策。私密资料留在可信离线环境。不要提交工作目录或密钥。
- Use 127.0.0.1 or ::1 for loopback. Remote calls require HTTPS and --remote. Only --auth reads LOGO_API_KEY. Inject it via a local secret manager. Keep keys out of URLs, commands and files. Check cost, forwarding and retention even for local gateways. Keep private work offline and out of public commits.

## 可选安装 / Optional Codex skill

整个技能目录复制到 $CODEX_HOME/skills/，通常为 ~/.codex/skills/。已有版本先比较，重开会话。工作台与示例仍从仓库使用。

Copy the entire skill folder into $CODEX_HOME/skills/ (usually ~/.codex/skills/). Compare existing versions first and reopen the session. Keep the repo for the separate studio and examples.

~~~powershell
$codexSkillsDir = if ($env:CODEX_HOME) {
  Join-Path $env:CODEX_HOME 'skills'
} else {
  Join-Path $env:USERPROFILE '.codex/skills'
}
New-Item -ItemType Directory -Path $codexSkillsDir -Force | Out-Null
if (Test-Path (Join-Path $codexSkillsDir 'empty-space-logo-design')) { throw 'Compare existing skill first' }
Copy-Item -LiteralPath './skills/empty-space-logo-design' -Destination $codexSkillsDir -Recurse
~~~

~~~text
使用 $empty-space-logo-design。先看我提供的品牌资料，区分事实和推断，给不同结构的黑白稿。选定后精修并验证实际尺寸。
Use $empty-space-logo-design. Inspect my brand materials, separate facts from assumptions and show distinct monochrome structures. Refine after selection and check actual sizes.
~~~

## 许可 / Licenses

原创代码、文档和自绘练习沿用 [MIT](LICENSE)，保留声明。外部作品、品牌、字体、模型和依赖按各自条款。仓库没有打包第三方二进制。若再分发运行环境，另查随包组件及声明。

Original code, docs and original studies use [MIT](LICENSE). Retain the notice. External works, brands, fonts, models and dependencies retain their own terms. No third-party binaries bundled. Check component notices separately before distributing an environment.

| 用途 / Role | 版本与上游 / Upstream | 许可 / Terms |
|---|---|---|
| CLI SVG | [resvg-py 0.6.0](https://pypi.org/project/resvg-py/0.6.0/) | MIT (binding) |
| CLI PNG | [Pillow 11.3.0](https://pypi.org/project/pillow/11.3.0/) | MIT-CMU |
| 可选试验 / Optional | [llama.cpp b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) | MIT |
| 可选试验 / Optional | [Qwen3-4B-GGUF](https://huggingface.co/Qwen/Qwen3-4B-GGUF) | Apache-2.0 |
