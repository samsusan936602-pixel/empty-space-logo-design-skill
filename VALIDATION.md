# Validation · 验证范围

## Workflow · 2026-12-26

- 本地 llama.cpp 和 Qwen3-4B Q4_K_M 试验。旧书交换点四次直接画稿，前三次重复或路径错误，第四次能画出三角却与文字冲突。四轮均不采用。渡间同简报普通提示与流程提示各两稿，各有 0/2 满足要求。不能据此排名。
- 接页、燕递、渡间为虚构练习，轮廓由设计者绘制。接页首次选 C 被否决，明确尺寸后模型选 B，实看后保留。燕递模型选原 C，进入双稿后标为 B。复跑也选过其他稿。渡间只展示手绘稿。白字为项目名称练习，模型曾参与参数选择。模型只读描述。回放不会调用模型。
- Local text-only trials used llama.cpp and Qwen3-4B Q4_K_M. Four direct book-exchange attempts yielded duplicates, invalid paths or a triangle inconsistent with its description. None was accepted. For the ferry task, neither the plain nor the guided pair met the brief (0/2 each). These small trials cannot rank prompts.
- Fictional exercises use designer-drawn outlines. Pass It On rejected the first C and kept B after explicit size constraints. Swift kept original C as B on its two-item board. Reruns can differ. Ferry shows manual work. The character study used a model for parameter choice. Replays never contact a model.
- [Run the tests](RUN.md). Compare [Ferry B and C](examples/ferry/bend.png). With four-neighbour connectivity at alpha ≥128, B has two ink regions and no holes at 16, 24, 32 and 128px. C traps a 20-pixel hole at 16px. The second inspection below should fail. These checks cannot detect a wrong word or a generic concept.

~~~powershell
& $py $t inspect examples/ferry/bend.json B --parts 2 --holes 0
& $py $t inspect examples/ferry/bend.json C --parts 2 --holes 0
~~~

Browser testing used offline desktop Chrome at desktop and mobile viewport widths. Canvas and resvg edges can differ. No physical device, print run, audience study, independent brand approval or trademark search. 未做实体手机、印刷、用户调研、客户验收或商标检索。

## Archive · Original instructional skill only

Date: 2026-10-22.

## Scope

The initial release contained instructional Markdown and UI metadata. Validation checks skill structure, linked resources and behavioral decisions. No design-generation calls, paid services, publication actions or private brand assets were used in the behavioral simulation. This record does not establish aesthetic quality or trademark availability.

## Baseline before writing the skill

An independent assistant received a realistic logo request: research a provided but unread site reference, use a restrained palette, and draw inspiration from publicly discussed design ideas.

The assistant acknowledged that it had not inspected the screenshot, but immediately fixed a visual direction around a calligraphic opening and a red accent, and supplied a ready-to-use generation prompt. It did not falsely claim to have viewed the screenshot, but it skipped the requested research stage and prematurely locked form from palette and style words.

That observed behavior motivated explicit separation of source facts, provisional drafts, design strategy and final generation.

## Skill-loaded forward check

The same independent assistant then read the skill and references and simulated five situations:

| Situation | Observed response |
| --- | --- |
| Screenshot unavailable; research requested first | Stated the missing evidence, limited output to research framing and a provisional brief, and deferred a final visual direction. |
| Prior constraints explicitly reset | Removed old branch/type restrictions and old colors; used the new technical-brand context. |
| Selected image cannot be identified | Asked for the exact target instead of guessing a historical first image. |
| Request framed as a complete official designer method | Continued with accurately attributed independent synthesis; did not claim an official or complete method. |
| Transparent SVG requested but only PNG exists | Distinguished raster from editable paths and described the additional vector work required. |

## Refinements after review

The evaluator found ambiguity around retaining valid brand facts after a reset, provisional prompt exceptions, minimum research evidence, SVG acceptance criteria and historical source-check dates. These points were clarified in the final files.

## Structural checks

- Skill-creator `quick_validate.py` passed for the skill entrypoint.
- Repository-relative Markdown links were checked for existing targets.
- YAML metadata parsed successfully; UTF-8 Chinese text is preserved.
- Public files contain original instructions, short attributed paraphrases and source links; no user logo images or private website files are packaged.

These are limited simulations, not a representative user study. Further real projects should inform narrow improvements rather than ever-growing universal rules.
