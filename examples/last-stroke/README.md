# 最后一笔，留不留？

同一份稿，一次只改一处。先在下面看三幅图，在心里念出这三个字，再向下读。

![三稿并排。左边留有独立的短撇，中横两端收起。中间拉平中横。右边拿掉短撇。](compare.png)

**下载仓库后，双击本目录的 [index.html](index.html)**。用三个按钮来回切换，也可以用 Tab 选中后按空格。点「反白」观察深底效果。在 100% 缩放下看页尾的四个尺寸。整个文件夹放在一起就能离线使用。GitHub 文件页只显示网页源码。

## 给「留白」这个工具画一张试样

这是一项自拟的仓库识别练习。要放在一本设计手册的页眉和网页标签上。「白」是名字里已有的字，纸页则来自翻看校样这个动作。先让人读到字，能再想到纸就够了。我们没有把它定为项目的正式标识。

- **01 保留弧线**。上部内白的左下角与下部内白的右上角朝相反方向弯。视线可以沿中横移动。
- **02 拉平中横**。读字仍然容易，翻动的感觉减弱。若受众首先需要清晰的字，平直稿也值得留下。
- **03 从 01 去掉上撇**。再读一遍。已经很容易读成「日」。删掉这笔会动到名字本身。

以上是作者自查。若想知道别人怎么读，只给评阅人看图，不给这段解释。先记他们的原话，再讨论解读是否重要。

## 模型实际做了哪一步

试验用了本机的 [Qwen3-4B Q4_K_M](https://huggingface.co/Qwen/Qwen3-4B-GGUF) 和 [llama.cpp](https://github.com/ggml-org/llama.cpp)。它只能读文字。直接索要矢量路径时，有两张图没有可见墨迹。换成有限的几何指令后仍有挖空整张图的情况，数张图都退化成相似的方框。这些稿全部退回。

我们重新画了字的骨架，让模型比较中横弯曲程度、厚度、撇与外框间距。模型先把不合格的原值交了回来。程序从 48 组数值中过滤出 6 组，模型再选出 01 所用的比例。最终保留的依据是渲染后的字形和纸页关系。模型未看过画面，给出的部分数值比较也有错误。

有了大图还差一步。最初的上撇在 16 像素时压到画布边缘。我们给主稿增加边距，另外重画了 [16 像素](icon-16.svg) 和 [24 像素](icon-24.svg) 的用途版。两处内白和分开的上撇，在这些尺寸应当保留。这个条件只适用于这件作品。

| 用途 | 文件 |
| --- | --- |
| 大小可调，编辑轮廓 | [主稿 SVG](mark.svg) · [白色路径 SVG，放在深底上](reverse.svg) |
| 透明位图 | [512 × 512 PNG](mark.png) |
| 单一变量比较 | [拉平稿](flat.svg) · [去撇稿](without.svg) |

## 换成你的项目

先给模型一份你有权提供的选稿和使用条件。复制这几句，把括号换成自己的内容。

```text
我选中的是 [文件或准确编号]，会用在 [实际位置和最小尺寸]。
保留 [能在图上指出的关系]。给我看两个对照，每次从同一张主稿出发。
第一张去掉一个可能多余的特征。第二张去掉一个你觉得与身份有关的特征。
保留其余轮廓、颜色和显示比例。先给图，再写你观察到的变化。
你若只能处理文字，写出可执行的修改步骤，列明哪些还要由我看图判断。
```

用[六个观察实验](../../skills/empty-space-logo-design/references/field-notes.md)继续。字标可以测字距或重心，包装可以测印刷后还看不看得见那道缝。请按项目重设问题。

## English · A deletion study

Download the repository and open `index.html` in this directory. Keep the files together. Select a plate and toggle **反白** for a dark background. At 100% zoom, the bottom row shows the primary at 16, 24, 32 and 48 CSS pixels. The two smaller sizes have their own drawings.

The Chinese character 白 means white. The middle stroke suggests a turning page. Plate 02 flattens the curve. Plate 03 removes the top stroke from 01 and risks changing the reading to 日, sun or day. These are the authors’ observations. Try showing the three marks without their captions.

A local text model proposed several unusable shapes. After we drew a new skeleton, the model helped choose proportions from six prechecked options. Its explanations included a faulty comparison. Inspect the actual geometry, print or screen test before deciding. For your own mark, remove one apparently decorative feature and then one defining feature, starting from the same original each time. Keep scale, color and every other feature fixed. Record the first reading of each drawing.
