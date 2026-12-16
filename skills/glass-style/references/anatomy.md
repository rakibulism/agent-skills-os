# Anatomy of the glass icons

A study of the eight project and article icons in `references/icons/`
(copies of `public/home/*.svg`, which the homepage uses). Every number here
was read out of those files. See `icons-sheet.png` for all eight at size.

## 1. The file structure: identical in all eight

Every icon is a 24 × 24 SVG built from the same five steps, in this order:

| Step | What it is | How it's done |
|---|---|---|
| 1 | **Dark shape, with the glass cut out** | `<mask>`: white everywhere (`M24 0H0V24H24V0Z`), glass shape in **black** (`Vector_2`). The dark shape (`Vector_3`) is drawn inside that mask. |
| 2 | **The dark again, blurred, only inside the glass** | `<mask>`: glass shape in **white** (`Vector_4`). Inside it, a `<g filter>` with `feGaussianBlur stdDeviation="2"` around a second copy of the dark shape. |
| 3 | **Glass** | The glass shape (`Vector_6`) filled with the glass gradient. |
| 4 | **Rim** | `Vector_7`: a separate filled path, a ring about **0.75** wide just inside the glass edge, filled with the rim gradient. |
| 5 | **Front (optional)** | `Vector_8`: a second dark shape drawn on top of everything (agent-skills, xsplit). |

There are **no strokes and no outlines anywhere**. Shapes are filled paths
only. The rim looks like a stroke but is a filled ring.

The filter regions are in user space and generous (the blur reaches 2–3
units past the shape), so the blur is never clipped by the filter box. Only
the glass mask decides where it shows.

## 2. The colours: identical in all eight

| Role | Gradient (always vertical, top → bottom) | Opacity |
|---|---|---|
| Dark | `#575757` → `#151515` | 1 |
| Glass | `#E3E3E5` → `#BBBBC0` | **0.6 at both stops** |
| Rim | `#FFFFFF` → `#FFFFFF` | 1 → **0** |

- Each gradient runs over **its own shape's height**. They are written as
  `gradientUnits="userSpaceOnUse"` from that shape's top `y` to its bottom
  `y`. With `objectBoundingBox` (`x1=0 y1=0 x2=0 y2=1`) you get the same
  result.
- **The rim fades out partway down the glass, not at the bottom.** Measured:
  - xsplit: 6 → 14 on glass 6–18, which is 67%.
  - open-icons box flaps: 6.5 → 11.8 on flaps 6.5–15.8, which is 57%.
  - open-icons top rim: 1.3 → 8.6 on glass 1.3–20.2, which is 39%.

  The covers use **0.58**. The result: a bright top edge that dies away, and
  no visible rim on the bottom half.
- The glass is **60% see-through**. So over the page background it reads as
  light grey. Over the blurred dark it reads as a soft mid-grey shadow. That
  shift is the whole effect.
- There is no other colour, no shine highlight and no drop shadow.

## 3. The shapes

- **Corners are continuous (squircle-like), not circular.** Toolist's corner
  over a span `s`, starting at (0, s):
  - `C (0, .65s) (0, .475s) (.0681s, .3413s)`
  - `C (.128s, .2049s) (.2049s, .128s) (.3413s, .0681s)`
  - `C (.475s, 0) (.65s, 0) (s, 0)`

  `glass.py` approximates this with one cubic per corner, its handles at 72%
  of the way to the sharp corner. At cover size the two can't be told apart.
- **The corner span is about 1/4 to 1/3 of the shape's short side.** For
  example, the agent-skills squares are 12 wide with corners of about 3.5.
- **Silhouettes are chunky and simple:** squares, a tag, a star, a feather,
  a box, a bookmark. Each one reads at 24 px.
- **Glass overlaps the dark by about 1/3 to 1/2 of its size.** That is
  enough to see a real patch of blurred dark, and enough of each shape
  stays clear to read it.

## 4. Each icon, layer by layer

The bboxes below are rounded and include the curve control points.

| Icon | Dark (behind) | Glass | Front / detail | The idea |
|---|---|---|---|---|
| agent-skills | square 1–13 | square 6–18 | dark square 11–23 | Three equal squares, each one step (+5, +5) down-right: dark, glass, dark. |
| article | four-point star 1.4–18.6 | feather 6–23, with a quill tail | none | The glass feather crosses the star's lower-right arm. |
| brands-logo | tag pointing right, x 6–23.7, y 6–22 | tag pointing left, x 0.3–18, y 2–18 | none | Two tags facing opposite ways. **The glass is upper-left and the dark lower-right.** |
| mockuperr | card, tilted | card 1–22.4, tilted the other way | none | Two cards fanned apart, glass in front on the left: a slight perspective. |
| open-icons | isometric box body 2–22.8 | open flaps, −0.15–24.15 (they go past the edge) | small glass label on the dark front face | A box seen from above-front. **The rim is split** into a left flap, a right flap and a top edge, each with its own fade. |
| reecap | rounded square 0.8–20.4, turned about −15° | square 6.5–22.5 | **dark play triangle on the glass** | The tilted dark square peeks out top-left. |
| toolist | big square 2–22 | bookmark 7.5–16.5, y 1–16.5 | none | Glass on top of dark, **sticking out above the dark's top edge**. |
| xsplit | square 1–14.6 | square 6–18 | dark square 5.2–23; a 0.76-wide vertical rim line down the middle of the glass | Like agent-skills, plus a split line. |

## 5. The rules these add up to

1. **Two to three shapes.** One dark behind and one glass in front. An
   optional third dark shape in front of the glass.
2. **Glass is always above the dark it overlaps.** Where they overlap, the
   dark shows through blurred. That is the only place the blur appears.
3. **The overlap is generous (1/3 to 1/2),** and diagonal or offset. Never
   centred and fully covered.
4. **Details are one small shape, if any:**
   - a dark mark on glass (play triangle);
   - a glass mark on dark (box label);
   - a split line (xsplit).
5. **Flat is the default.** Perspective appears only as a slight tilt
   (reecap, mockuperr) or an isometric object (open-icons), always drawn as
   flat 2D shapes. It is never 3D-projected.
6. **No outlines, strokes, texture, colour, shine or drop shadow.**
