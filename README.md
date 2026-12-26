# 留白 Logo 设计 Skill

**Empty Space Logo Design** — 为 Codex 等支持文件型 skill 的助手提供一套以品牌语境、负形与感知为核心的原创 Logo 设计流程。

Inspired by publicly discussed ideas of emptiness, naturalness and sensory design, including Kenya Hara's published work. This is an independent practical synthesis, not an official or complete Kenya Hara methodology.

这个 skill 关注三个问题：为什么是这个形、空白在表达什么、它放到真实环境里是否成立。它不预设朱红、宣纸、梅花、字母或固定笔画数量，也不把“大师风格”当作万能提示词。

[用自己的模型开始](skills/empty-space-logo-design/references/studio.md) · [虚构短渡简报](examples/ferry/brief.json) · [离线手绘三稿](examples/ferry/drafts.json)

![渡间三稿、大图与小尺寸和反白对照](examples/ferry/compare.png)

## 能做什么

- 阅读真实网页、配色、字体和品牌资料，形成可执行的设计简报。
- 将空、减法、自然与材料感知转化为原创形式判断。
- 生成有实质差异的概念，处理选稿、反馈和小幅精修。
- 检查小尺寸、负形、透明底及网页等实际应用。
- 区分公开来源、用户偏好和独立推导，保留交付与发布的授权边界。

它不是自动生成网站、商业 Logo SaaS 或特定模型的客户端，不包含用户品牌素材、书籍扫描或他人商标包。

## 安装到 Codex

把 `skills/empty-space-logo-design/` 整个文件夹复制到你的 `$CODEX_HOME/skills/`；未配置 CODEX_HOME 时通常是 `~/.codex/skills/`。重新打开会话使客户端发现新 skill。

PowerShell 示例（先将仓库克隆到本地，并在仓库目录执行）：

```powershell
$codexSkillsDir = if ($env:CODEX_HOME) {
  Join-Path $env:CODEX_HOME 'skills'
} else {
  Join-Path $env:USERPROFILE '.codex/skills'
}
New-Item -ItemType Directory -Path $codexSkillsDir -Force | Out-Null
Copy-Item -LiteralPath './skills/empty-space-logo-design' -Destination $codexSkillsDir -Recurse
```

如果目标 skill 已存在，请先对照已有内容再更新。其他兼容助手可使用其文档规定的 skill 目录。

## 使用

```text
使用 $empty-space-logo-design。先研究我提供的网站截图与品牌资料，
再为这个品牌设计简约、有辨识度的标志。请说明哪些是来源事实，
哪些是你的设计判断；先做概念，选定后再精修和验证实际尺寸。
```

也可以只要求研究简报、生成提示词、评稿或精修。查看 [SKILL.md](skills/empty-space-logo-design/SKILL.md) 和其中按需加载的参考文件。

## 来源与方法边界

资料以 MUJI 官方访谈、原设计研究所的 HAKKIN 和 SIMOSE 项目说明等一手网页为基础，列于 [sources.md](skills/empty-space-logo-design/references/sources.md)。只提供短释义与链接，不复刻成品或转载整本著作。

本仓库的反馈诊断、图像保真、文件交付和尺寸验证步骤，是独立实践总结。它们不应被称为原研哉的原话、官方规范或其完整内部工作流程。本项目不与原研哉、MUJI 或原设计研究所存在官方关联。

## 验证

结构验证使用 skill-creator 的 `quick_validate.py`；行为验证采用独立助手的无 skill 基线与加载 skill 后的情境检查。详细范围、结果与限制记录在 [VALIDATION.md](VALIDATION.md)。结构通过不等于审美效果保证。

## License

原创 skill 指令与文档采用 [MIT License](LICENSE)。链接到的第三方资料及其品牌、图像、商标不在此授权范围内。
