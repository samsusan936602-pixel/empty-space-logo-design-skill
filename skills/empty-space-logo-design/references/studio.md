# 用自己的模型做一枚标志

先选一件小事。比如渡口每天发生的事是从一岸到另一岸。把两块黑形中间的白地堵住，渡口还在吗？这个问题比“高级一点”容易验证。

## 只用聊天和画图工具

将方括号换成自己的内容，发给你信任的模型。只放获准分享的事实。能看图的模型才附上允许使用的实景图。纯文字模型可以给草图说明，再交给绘图模型或自己在矢量编辑器里画。

~~~text
名称 [ ]。给 [谁] 在 [位置、尺寸、底色] 用。必须留住 [一个字或一个动作]。避开 [ ]。
把观察和猜测分开。从日常使用找一个能画出的关系。画两种原创黑白稿，
一个试实体轮廓，另一个让白地参与。若名字更重要，直接推敲字形或字距。
同画幅，标 A/B。先给纯图，别用材质、长解释或应用效果图。
再说每稿最易误读成什么。不会画时逐稿给可执行的轮廓说明，别假装见过图。
~~~

先遮住说明看图。记下第一眼读成什么，再把图缩到真实使用大小、反白。中文逐字和正确字样对读，图像模型画错的字不能直接描成正式字标。保留本轮原文件和编号，反馈可复制如下。

~~~text
本轮选 [文件名和编号]，保留 [具体关系]。在 [尺寸] 看到了 [问题]。
并排展示原件、只改 [一处]、完全去掉它三个版本。不要动其他部分。
如果解决不了，说明要回退到哪稿。先让我看，再导出。
~~~

手工交付时，在矢量编辑器中重建闭合轮廓，核查字体授权与轮廓，另存可编辑源文件、透明 PNG、白色版和实际尺寸。只拿到位图就标为草图。想把聊天结果接入下方程序，可将上面的画图要求换成下方 `prompt` 的输出，保存裸数组为 `mine.json`，从 `proof` 开始。

## 本地做一轮

从仓库根目录运行。参考环境 Python 3.12，在独立虚拟环境安装 `python -m pip install -r requirements.txt`。安装依赖可能需要联网。已备好对应平台的 wheel 时可加 `--no-index --find-links WHEELS`。装好后以下流程全离线，不需要模型。示例为 PowerShell，其他终端可将 `$tool` 换为脚本相对路径。

~~~powershell
$tool = 'skills/empty-space-logo-design/scripts/logo.py'
python $tool proof examples/ferry/drafts.json board
~~~

打开 `board/compare.png`，按实际像素看。A 两端有钩，像链条。B 白地斜贯两岸，转弯处还有余量。C 加上了船身，两段岸线却容易被读成眼睛。这里选 B 演练，先在现场核实它会不会被看成斜杠。把两次输出的 64 位值分别粘贴到提示处。

~~~powershell
$proof = Read-Host '粘贴 proof 输出末尾的值'
python $tool lock board B $proof locked
$key = Read-Host '粘贴 lock 输出末尾的值'
python $tool export locked $key kit
python $tool verify locked $key kit
~~~

`locked` 保存全部原稿和选择，单独保管 lock 值。校验可发现意外换稿，不能证明作者身份。导出与验证请用相同环境和版本，换平台渲染或换行转换可能改变字节。所有新目标必须不存在，换目录名重跑即可。不要把工作文件提交到公开仓库。

`kit/mark.svg` 与所选 SVG 字节一致。另有反白 SVG、两套 16/24/32/128/512px 透明 PNG、对照和 SHA-256 清单。反白图放在深色底看。内部对照含落选稿，外发前单独挑选授权文件。检查孔洞和间隙、对比度、实际触点与近似风险。通过 verify 仅代表文件吻合。

## 换成你的模型

复制 examples/ferry/brief.json 到自己的工作目录，编辑 name、use、cue 三个非空文本，每项最多 600 字。以下假设新简报为当前目录的 my.json。先审阅即将发送的文字。只有 ask 发起请求。

~~~powershell
python $tool prompt my.json
python $tool ask my.json mine.json --base http://127.0.0.1:8080/v1 --model my-model
python $tool proof mine.json my-board
~~~

将端口和模型名改为你已启动的服务。接口为非流式 POST 到 base 后的 /chat/completions，读取 choices[0].message.content。可选 `--schema` 请求 JSON Schema 数组，适合实测的 llama.cpp 与 Qwen3-4B 组合。若服务只接受对象或不支持结构输出，去掉该参数，要求纯 JSON。模型输出有随机性。先在服务端关闭思考文本输出。远程服务须自行确认成本、保密与目的地址，使用 HTTPS 并显式加 `--remote`。仅 `--auth` 读取环境变量 LOGO_API_KEY，请用本机秘密管理工具注入。不要在命令、简报、URL 或反馈中写密钥。客户端禁用代理与重定向，回环服务本身也可能转发，请确认其配置。

默认只发送简报三个字段。显式传入 --options 会额外发送所列候选的 idea 和 risk。回复须为 2–4 项数组，每项只有 idea、risk、path 三个字符串。参考 examples/ferry/drafts.json。路径是单色 evenodd 闭合轮廓，100 格画布，3–97 的坐标，最多四位小数，空格分隔。逐条写大写 M L H V Q C Z。每项最多 12000 字符和 2400 个指令与数字，整份文件最多 256000 字节。拒绝 XML、字体、图片、描边和脚本。复杂字标、横版或其他画幅可走手工路线。

若失败，检查服务是否返回代码围栏、空图、重稿或过细路径。先用 prompt 转到聊天工具修复数组，另存后 proof。失败不会自动替换成演示。若只得到封闭的框，保留原稿作 A，把上下边删去，错开两端再画 B，复查白缝是否贯通。试加一个提示用途的细节，再删掉它。比如横船在小尺寸可能只剩一横。优先保留看得见的差异。每轮复制到新数组，重新 proof、看图、lock、export。保留旧选稿便于回退。

## 当模型画不准，改让它从自己的轮廓里挑一稿

试做同一份渡口简报时，本机 Qwen3-4B 的普通提示两稿中一稿闭合却没有通道，另一稿路径无效。按本手册的造形提示重试，两稿都没有闭合。各试一次，不能据此排名。下面换一种分工，先画出你允许改变的范围。

1. 复制 examples/swift/brief.json 和 options.json。写你自己的使用位置和优先级。画一个基准 A，再画 2–3 个变体。每项的 path 换成自己的单色路径。保持 A 不动，逐个试开口宽度、部件位置或字距。在 idea 里准确写出差异和单位，risk 里写代价。可以拿 examples/ferry/drafts.json 作另一种输入，搭配它自己的简报。
2. 先 proof 全组。按实际意图分别 inspect 每项。下方燕子预期一整块、无孔。渡口 B 预期两岸、无孔。字标不要沿用这组数。删掉明显不成立的选择后再交给模型。options 不会自动筛掉不合意的结构。
3. 模型只读简报和描述。先用 prompt 核对外发内容，聊天用户可让自己的模型按提示回一个字母，再从数组中复制 A 和它选的那一项，按此顺序存成新数组。使用兼容服务时 ask 自动做这步。路径字段留在本机，勿将私有内容写进描述。新数组里第二张一律显示为 B，原编号见命令输出。
4. 看图决定是否采用。若两张都不行，改候选重来。按上文 lock、export、verify 交付。先留存本轮文件和原编号，复跑换新目录。

~~~powershell
$tool = 'skills/empty-space-logo-design/scripts/logo.py'
$x = 'examples/swift'
python $tool proof "$x/options.json" allbirds
foreach ($id in 'A','B','C','D') { python $tool inspect "$x/options.json" $id --parts 1 --holes 0 }
python $tool prompt "$x/brief.json" --options "$x/options.json"
# 只在已启动、确认可信的服务上执行下一行，替换地址与模型名
python $tool ask "$x/brief.json" mine.json --options "$x/options.json" --base http://127.0.0.1:8080/v1 --model qwen3-logo --schema
python $tool proof mine.json myboard
# 无服务时独立回放已保存的那一轮
python $tool proof "$x/drafts.json" recorded
~~~

inspect 在 16、24、32、128px 下把 alpha ≥ 128 的像素作为墨色，按上下左右相接统计。未通到边缘的底色区算孔。最小面积按像素计，0 表示没有孔。省略两项预期值就只观察。指定后任一尺寸不符会以非零状态退出。尖角可能被算成孤点。图形保持连通也可能被认错，请看实图。

### 燕递 / Swift

虚构的手写信寄送服务。最初的尖翼长尾在 16px 分出两个孤点。将翼尖和尾尖切平，留下翼下的白三角。用四张实图缩小范围。本地 Qwen3-4B Q4_K_M 经 llama.cpp 选 C 与 A 对比，作者看图采用了 C。相对 A，翼尖从 y=23 提到 16，尾叉从 x=19 深到 25，端厚都为 9。尾端分得更开，鸟翼上扬，仍可能被看成其他鸟。信封感是意图，未经观众确认。模型没有看图、绘制轮廓或批准成品。重跑可能选其他稿。下载仓库后在浏览器打开 examples/swift/index.html，可看信封和 16px 发件状态的屏幕校样。

**Using your own silhouettes.** Keep a baseline A and two or three alternatives in the options array. Describe each change and possible misreading. Render all options first and check the sizes that matter. Only the brief, ideas and risks go to the model with --options. The returned letter selects an alternative to compare against A. It becomes B on the new board. Review before locking. In this fictional mail service example, the model chose C. The designer accepted its raised wing and deeper tail fork. Replay drafts.json offline to see that exact decision.

## 从斜杠退回到水道 / A channel at 16 pixels

渡口第一轮选的 B，摘掉名称后很像一道斜杠。第二轮把它放在 A 位置，另画两条弯曲水道。先看 examples/ferry/bend.png 的原尺寸小图，再执行下面两条。B 让开两端，C 向水中多探出 7 格，其他控制点不动。

~~~powershell
python $tool inspect examples/ferry/bend.json B --parts 2 --holes 0
python $tool inspect examples/ferry/bend.json C --parts 2 --holes 0
~~~

第二条预期失败。在测试环境中，C 的 16px 白地在四邻域规则下多出一个 20 像素的孔，24px 又打开。B 四档都保有连续的白地。两块墨形数相同，单看黑形数会漏掉问题。B 仍有叶片的联想，建议和站名并用。若想进一步试，可把 B 的 H56、H44 改成 H59、H41，另存后重测。

The second command should fail. Both banks survive, but the channel in C closes at 16px under the four-neighbour test. Compare the actual marks before deciding whether the gap matters to your design.
