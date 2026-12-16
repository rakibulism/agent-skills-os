# How the homepage covers got here, and what he turned down

This is the history of the section covers on the homepage "My writing"
cards (Short stories, Novels, Series, Rakibulism), December 2026, branch
`home-heading-stories`. Read it before you propose anything for these
covers, so you don't offer him something he already rejected.

## The order things happened in

1. **Hand-drawn line art** (ink strokes, 1.4 wide) with a ground line.
   - He said the ground line must not end abruptly at the card edges.
   - Fading the ends with a mask or gradient was rejected. He wanted no
     visible start or end point at all.
   - Redrawing as one continuous line was rejected ("ager ta back korao").
   - What he accepted: the ground runs **only under the object, never to
     the card edge**, and every loose stroke end is **snapped onto another
     line**, so no line has a visible start or end.
2. **The Series and Rakibulism drawings were replaced** ("i hate them"):
   leaning books became a spiral notebook, and a paper plane became a
   standing mirror.
3. **The project icons' glass feel was added to the line art.** Dark back,
   frosted glass, a rim, and the dark blurred through the glass.
   - **Hover motion was removed.** He called it bad UX. Covers stay still.
4. **Lines over dark parts were made light** (`#ededf0`), as in the icons.
   - That needed a study of the icon SVGs. These were wrong at first and got
     fixed:
     - the glass gradient was horizontal; it is **vertical**;
     - a "shine" fill was removed (the icons have none);
     - the rim faded only to 0.2; it now reaches **0 at 58%**.
5. **He asked to drop the line art** and try the icons' own layered style.
   The study is in `anatomy.md`. Flat and perspective versions were both
   built and shown on the real cards.
   - **Perspective was turned down.** Turning the shapes 34° about a
     vertical axis with depth only made them look squashed and skewed. The
     person and the small novel came out distorted, and the drawings got
     smaller and harder to read. He agreed: "youre right".
   - **Flat is final.** That is the version in `SectionCovers.tsx`, and
     `scripts/glass.py` regenerates it exactly.

## Rules that came out of this, for any cover in this style

- **Flat, not 3D-projected.** If you want depth, draw it the way open-icons
  does: tilted or isometric flat shapes.
- **No hover motion** on cards or covers.
- **No outline, ground line or loose strokes.** In the glass style there
  are no lines at all.
- **Two or three chunky shapes plus at most one small detail.** At first
  the novel had two glass bands across the dark book. They read as clutter,
  and the one glass label on the front book reads better.
- **Size: about 70% of the card's cover height.** At `h-36` in an `h-44`
  cover area the art nearly touched the edges. `h-28` gives it the same air
  the icons have in their tiles.
- **Black and white only.** That is a site-wide rule, and the icon colours
  already obey it.
- **Show it on the local preview and get his OK** before any commit or PR.

## Small things that went wrong, and how to avoid them

- **A mirror frame drawn as a plain dark shape** blurred into its own glass
  and turned the mirror muddy grey. Use the `ring` kind: it is cut out but
  never blurred. Then put whatever should appear in the mirror on a `seen`
  layer.
- **A reflection drawn as a normal dark shape** showed outside the mirror.
  `seen` shapes only show through the glass.
- **Catmull-Rom curves through rectangle corners overshoot** and make
  "ears". Use `rpoly` (soft corners) for anything with corners, and
  `smoothclosed` only for round things (heads, ovals).
- **The blur got clipped on narrow shapes** when the filter used the
  default `objectBoundingBox`. Use `filterUnits="userSpaceOnUse"` over the
  whole canvas, as the icons do.
- **Quick Look (`qlmanage -t`) crops to a square.** Render sheets on a
  square canvas, or check in the browser.
- **Dark mode: the browser's colour-scheme emulation does nothing here,
  and neither does adding `.dark` to `<html>` by hand** (that half-applies:
  the card bodies stay white). Switch it the site's own way:
  1. open the sidebar (the `/` key or "Open sidebar");
  2. pick **Dark**;
  3. afterwards set it back to **System**.

  Checked on 2026-12-16. The covers use fixed colours, like the icons, so
  in dark mode:
  - the top of each dark shape (#575757) still stands off the cover well
    (#232323);
  - the bottom (#151515) sinks into it a little.

  The article icons do exactly the same.
