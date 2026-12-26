# Empty Space · Logo design

[中文教程](README.md)　**[Download ZIP](https://github.com/samsusan936602-pixel/empty-space-logo-design-skill/archive/refs/heads/main.zip) → extract all → double-click [studio.html](studio.html) → English**. GitHub shows the source. Open your local copy. No Python, account or key needed.

![Four open books with different bookmark depths, small sizes and reversals](examples/relay/compare.png)

**Pass It On** · A reader leaves a bookmark for the next person. Which right page still has enough paper under the ribbon? A fictional book exchange at actual size ![24 px](examples/relay/mark-24.png) · [Get B as SVG](examples/relay/mark.svg) · [CLI, models and installation](RUN.md) · [Evidence](VALIDATION.md)

## Start with your own brief

1. Enter the exact name, a person and viewing size, then one action worth keeping. Try one line per box below. Use only material you may share.
2. Choose **Prepare prompt**, save brief.json, review the text and copy it into your chat model. Paste its entire array from [ to ] and choose **Compare drawings**. To explore first, **Try sample** opens hand-drawn ferry studies. Their downloads start with sample-.
3. Look at 16, 24 and 32 px and white on dark before opening **Idea & risk**. If neither works, try the next section. Choose **Lock B** only if B works here. Save drafts.json and note the letter. Download SVG and transparent PNG for Ink and White. Check the icon in its actual button.
4. Record a misread such as “At 24px I see towers. Keep the left page and shorten only the ribbon.” Choose **Prepare revision prompt**. Review the included path before sharing. Save old versions first. Going back unlocks the board. Replace the array to compare again. Reload clears the page. Restore via **I have JSON**, paste the saved array and lock again.

~~~text
Pass It On
Community book exchange, 24px borrow button and bag stamp
Leave a bookmark for the next reader. Keep the open book and a long tab on the right page. Require a tip y of at least 50 and at least 12 units of paper below.
~~~

## When drawing fails, ask for one letter

For a format error try “Keep the concepts. Return just a two-item JSON array. Each object has only three nonempty strings named idea, risk and path. Start each contour with M, end with Z and repeat the uppercase command before each group of coordinates. No code fences.” If duplicates, empty shapes or triangles described as books persist, stop asking for coordinates.

1. Enter the three lines above and click **Prepare prompt**. Skip the drawing prompt. Open [options.json](examples/relay/options.json) in a text editor, paste its entire contents in the drafts box and compare. To match the recorded input use the three values in [brief.json](examples/relay/brief.json) and the Chinese interface.
2. Open **Ask my model to choose a letter** below the board. Review and copy this second prompt. It contains the brief, ideas and risks. For `{"pick":"B"}`, compare A with B on screen. **Do not paste the letter response into the drafts box.** You can choose without a model too.
3. The designer drew the contours. A is a plain book. Local Qwen3-4B first picked C. Its lower edge looked fragile despite passing the connectivity check. We rejected it. With the two numeric limits added, another run picked B. D looks like a shallow nick. We kept B for the visible strip of paper. Pair it with the name because a ribbon alone cannot explain an exchange. [Recorded A/B](examples/relay/drafts.json) replays that choice. The constraints largely determine the answer. The model saw descriptions only.
4. Copy options.json. Keep your original as A and draw two or three alternatives. Describe each visible change and risk. To practice, change B from `V56 L74 48 L82 56` to `V60 L74 52 L82 60`, update its description and check the bottom edge. For a different business start with its own gesture. Renaming the book misses that step. Return to sketches if none works.

## Image models and paper sketches

~~~text
Draw two separate black silhouettes for [name], seen by [person] at [size and location].
Keep [action]. In A use the outline. In B use the gap. Same frame, white ground.
Leave out lettering, shadows, textures and mockups.
~~~

Import your own sketch into a vector editor such as Inkscape. Lock the reference and draw closed filled shapes with the Bézier tool on a new layer. Alternatively try Path → Trace Bitmap with a single brightness cutoff. Move the result aside. Remove background, specks and double edges. Correct holes. Hide the image and check that only paths remain. Verify spelling, glyphs and font rights.

Duplicate the artboard for A, B and a version with one detail removed. Compare actual-size exports on light and dark. Keep editable source, a path-only SVG without the reference, transparent PNGs and a white version. Reopen and inspect edges, transparency and gaps. Wide wordmarks can stay in the editor.

The studio accepts restricted JSON only. It cannot load images or whole SVGs. To join the board, redraw simplified silhouettes on the [100-unit grid](RUN.md), copy each path into its path field and fill in idea and risk. Raw d values with transforms, relative commands or strokes need conversion first.

## What does one stroke do?

![Three studies of the character for white](examples/last-stroke/compare.png)

A page turns in the left crossbar. Flatten it in the centre. Remove the top stroke on the right and 白 (white) starts to read as 日 (sun). Open the extracted [lettering study](examples/last-stroke/index.html) for optical sizes, [Swift](examples/swift/index.html) for a fictional mail service and [Ferry](examples/ferry/bend.png) for a channel closing at 16px.

[Kenya Hara’s MUJI interview](https://www.muji.com/my/flagship/huaihai755/archive/hara.html) invites room for interpretation. Study the relationships preserved in [Yamato](https://www.ndc.co.jp/en/projects/yamato/) and the physical setting of [SIMOSE](https://www.ndc.co.jp/en/projects/simose/). See Nippon Design Center’s individual team credits and [six exercises in Chinese](skills/empty-space-logo-design/references/field-notes.md). These exercises are independent. No endorsement or equivalence is claimed.

The page sends and stores nothing automatically. Consider chat providers, cloud models and synced folders before sharing. [Codex installation, privacy, dependencies and licensing](RUN.md) · Original files under [MIT](LICENSE). Check similar marks, fonts and trademark rights separately.
