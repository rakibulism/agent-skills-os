---
name: glass-style
description: Draw artwork for rakibulism.space in the glass style of the project and article icons (public/home/*.svg). The style has chunky flat shapes, a dark shape behind, frosted glass in front with the dark blurred through it, a thin fading white rim, and no outlines. Use it when he asks for a new cover, card illustration or icon "like the project icons", "glass style", "iconic layer", or gives one image or object and asks for it in this style. Also use it to change the homepage section covers (SectionCovers.tsx).
version: 1.0.0
tags: [design, illustration, icons, svg, glass]
inputs:
  - name: subject
    description: What to draw, as one image, one object or one idea (for example "an open book" or a reference picture).
    required: true
  - name: surface
    description: Where it goes (a homepage card cover, a tile icon), which sets the canvas (48 x 24 or 24 x 24) and the size.
    required: false
author: rakibulism
author_url: https://rakibulism.space
---

# Glass style

Every new piece in this style must look as if it belongs in the same set as
the eight project and article icons. This file is the procedure. Use these
files next to it:

| File | Read it for |
|---|---|
| [`references/anatomy.md`](references/anatomy.md) | The study of the icons: layer order, colours, corners, overlap, and each icon layer by layer. **Read this first.** |
| [`references/lessons.md`](references/lessons.md) | What he turned down (line art, hover motion, perspective, ground lines) and why. **Read this second.** |
| [`references/final-build.md`](references/final-build.md) | The end-to-end record of the shipped "My writing" section: every file, class, token, string and coordinate, how each was checked, what is left, and how to rebuild it from nothing. |
| [`references/ReadingCards.snapshot.tsx`](references/ReadingCards.snapshot.tsx) | The shipped card grid, as it was when the record was written. |
| [`references/icons/`](references/icons/) | The eight source icons, and `icons-sheet.png` showing all of them. |
| [`references/covers/`](references/covers/) | The four shipped covers as standalone SVGs, and `sheet.png` (flat row, then the rejected perspective row). |
| [`references/SectionCovers.snapshot.tsx`](references/SectionCovers.snapshot.tsx) | The shipped React component, as it was when this skill was written. |
| [`scripts/glass.py`](scripts/glass.py) | The generator. It turns layers into SVG paths, preview sheets and TSX props. |

## The recipe

These values are exact. Don't round them or "improve" them.

| Part | Value |
|---|---|
| Canvas | `viewBox="0 0 48 24"` for a wide cover, `0 0 24 24` for an icon. The height is always 24, so the icon numbers apply unchanged. |
| Dark | Vertical gradient `#575757` → `#151515` over the shape's own height. |
| Glass | Vertical gradient `#E3E3E5` → `#BBBBC0`, both stops at opacity **0.6**. |
| Rim | Vertical gradient `#fff` (opacity 1) → `#fff` (opacity 0) at offset **0.58**. Draw it as a 1.5 stroke **clipped to the glass**, which gives a 0.75 inner ring. |
| Blur | `feGaussianBlur stdDeviation="2"`, `filterUnits="userSpaceOnUse"` over the whole canvas plus margin. |
| Corners | Soft and continuous (`rpoly`). The corner is about 1/4 to 1/3 of the shape's short side. 2.0–2.6 is right for a 9–12 wide shape on the 24 grid. |

Never use strokes or outlines (the rim is the only stroke, and it is
clipped). No other colour, no shine, no drop shadow, and no hover motion.

### Layer order

This is the same in the icons, in `glass.py` and in `<GlassCover>`:

1. `dark` and `ring` shapes, masked so the glass is cut out of them.
2. Inside a clip to the glass:
   1. `dark` and `seen` shapes, blurred;
   2. the glass fill;
   3. the rim.
3. `front` shapes: dark, in front of the glass.
4. `label` shapes: a `#3a3a3a` base under a glass fill, sitting on a front
   shape.

### Layer kinds in `glass.py`

| Kind | Use it for |
|---|---|
| `dark` | The main dark shape behind the glass. |
| `glass` | The frosted shape in front. One or more. |
| `front` | A dark shape in front of the glass, like the third square in agent-skills. |
| `label` | A small glass mark on a front shape, like the box label in open-icons. |
| `ring` | A dark frame around the glass that must **not** blur into it, such as a mirror or window frame. |
| `seen` | A dark shape that exists only behind the glass, so it appears only through it, blurred. Use it for a reflection or for something seen through a window. |

## How to do it from one image or one word

1. **Name the idea in one sentence.** For example: "Series = one chapter
   after another." The object has to carry that idea.
2. **Reduce it to 2–3 chunky silhouettes.**
   - Each one must still read when filled solid.
   - Drop texture, lines, text and small parts.
   - If a reference image has detail, keep at most **one** small detail: a
     label, a mark, a split line.
3. **Give each silhouette a role.**
   - The biggest or heaviest part is `dark`, behind.
   - The part that is lighter, see-through or "the content" is `glass`.
   - Overlap them by **1/3 to 1/2** on a diagonal or an offset. Never
     centre one on the other.
   - Add a `front` dark shape only when it adds meaning, as in a sequence or
     a stack.
4. **Place them on the canvas.**
   - On 48 × 24, keep the drawing inside about **x 9–39 and y 1.5–23**, so
     it sits centred with air on all sides.
   - Shapes that stand on something share one baseline. The Novels books
     all stand on y = 21.5.
5. **Write it as a function in `scripts/glass.py`**, next to the four worked
   examples (`stories`, `novels`, `series`, `rakibulism`). Then add it to
   `COVERS`.
6. **Render a sheet and look at it:**
   - `python3 scripts/glass.py sheet /path/to/sheet.svg`
   - `qlmanage -t -s 1600 -o <dir> sheet.svg`, then Read the PNG.

   Check each of these:
   - Does it read at a glance?
   - Is there a real patch of blurred dark under the glass?
   - Does the rim show only along the top?
   - Is nothing cut off?
7. **Put it on the site.**
   - `python3 scripts/glass.py props NAME` prints the path strings.
   - Add a component to `src/components/home/SectionCovers.tsx` that renders
     `<GlassCover id="cover-NAME" dark={[…]} glass={[…]} … />`. The id must
     be unique on the page, because the gradients, mask and filter ids hang
     off it.
   - Use `className="h-28 w-auto"` inside an `h-44` cover area.
8. **Show it on the local preview, compared with the alternatives, and wait
   for his OK.** Only then run `rm -rf .next && npm run check`, commit and
   open a PR. He is a designer: show it, don't describe it.
9. **Run `python3 scripts/glass.py check`.** It confirms that
   SectionCovers.tsx still matches the generator. If you change one, change
   the other.

## The four shipped covers

These are the worked examples. Their shapes are in `glass.py`.

| Cover | Idea | Layers |
|---|---|---|
| **Short stories** | One sitting: a book lying open. | `dark`: the cover, a shallow V with the spine lowest. `glass`: two pages that rise toward their outer edges, with a 1.8 gap at the spine. |
| **Novels** | Books on a shelf. | `dark`: a tall book. `glass`: a book leaning −13° onto it. `front`: a shorter dark book. `label`: a glass label on that book's spine. All stand on y = 21.5. |
| **Series** | One chapter after another. | Three 11 × 15 pages stepped (+6, +3): `dark`, `glass`, then `front`. |
| **Rakibulism** | Being yourself. | `dark`: a person (a head with r 3.3, and shoulders). `ring`: an oval mirror frame. `glass`: the mirror. `seen`: the person again at 78%, appearing in the mirror, blurred. |

## Don'ts (all came from him)

- Don't use perspective or 3D projection. It was tried and turned down.
  Flat only.
- Don't add hover motion.
- Don't add outlines, ground lines or hand-drawn strokes.
- Don't use colour.
- Don't commit before he has seen it on the preview.
