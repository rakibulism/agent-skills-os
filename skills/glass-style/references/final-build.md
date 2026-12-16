# Final build record: the homepage "My writing" section

This is the end-to-end record of everything confirmed in the final stage.
Every value was read from the code on 2026-12-16. Nothing here is from
memory.

| | |
|---|---|
| **Branch** | `home-heading-stories` |
| **Worktree** | `../rakibulism.space-heading` |
| **Based on** | `main` at `708a906` (#105, "Stories from Khulna") |
| **Status when written** | Not committed. Shown on the local preview (`next dev -p 3458` from the worktree). Approved by him. |

Read `lessons.md` for *why* each choice was made, and what he turned down on
the way. This file is *what* was built and *how*, file by file, plus how it
was checked and what is still left.

---

## 1. What he sees

1. Under the bio there is one section heading, **"My writing"**, shown in
   the reader's language.
2. Under it are **four equal cards, two by two** on screens 640 px and wider
   (Tailwind `sm`), and one column on phones:

   | | Left | Right |
   |---|---|---|
   | **Row 1** | Short stories | Novels |
   | **Row 2** | Series | Rakibulism |

3. Each card has:
   - a grey cover area with a **glass-style illustration** (flat, still, no
     hover motion);
   - a line under the cover;
   - the title and a one-line description.
4. **There is no longer a separate "Philosophy" section under the cards.**
   Rakibulism is the fourth card.
5. Card borders are a little stronger than before.

---

## 2. Every change, file by file

These are 16 tracked files (15 modified, 1 deleted), plus this skill folder.

### 2.1 Heading text: `src/lib/i18n/translations/*.ts` (10 files)

Key: `home.reading.label`. The old value was the "Stories from Khulna"
heading from #105.

| Locale | Before | After |
|---|---|---|
| en | Stories from Khulna | **My writing** |
| bn | খুলনার গল্প | **আমার লেখা** |
| bn-Latn | Khulnar golpo | **Amar lekha** |
| ar | حكايات من خولنا | **كتاباتي** |
| de | Geschichten aus Khulna | **Meine Texte** |
| fr | Histoires de Khulna | **Mes écrits** |
| hi | खुलना की कहानियाँ | **मेरा लेखन** |
| ur | کھلنا کی کہانیاں | **میری تحریریں** |
| zh-CN | 库尔纳的故事 | **我的作品** |
| zh-TW | 庫爾納的故事 | **我的作品** |

The card titles and descriptions (`home.reading.stories / novels / series`)
did **not** change.

### 2.2 The unused "Philosophy" label: removed

The "Philosophy" heading was only shown by `PhilosophyCard` and by one line
in the markdown version. Both are gone, so the key was removed.

- `src/lib/i18n/types.ts`:
  - before: `philosophy: { label: string; title: string; description: string };`
  - after: `philosophy: { title: string; description: string };`
- All 10 locale files: removed `label: "…", ` from the `philosophy: { … }`
  line. These are the removed values:

  | Locale | Removed label |
  |---|---|
  | en | Philosophy |
  | bn | দর্শন |
  | bn-Latn | Darshon |
  | ar | فلسفة |
  | de | Philosophie |
  | fr | Philosophie |
  | hi | फ़लसफ़ा |
  | ur | فلسفہ |
  | zh-CN | 哲学 |
  | zh-TW | 哲學 |

  `title` ("Rakibulism") and `description` (for example "The philosophy of
  being yourself.") are unchanged and still used, by the fourth card.

### 2.3 `src/components/home/PhilosophyCard.tsx`: deleted

- It was a `<section id="philosophy">` holding the "Philosophy" heading and
  one `Card` to `/rakibulism` with `RakibulismSectionCover`.
- Nothing linked to `#philosophy`. That was checked with a grep of `src`.
  The only "philosophy" string left in that sense is a bio key in
  `markdown.ts`.

### 2.4 `src/app/[locale]/page.tsx`

- The `import { PhilosophyCard } …` line was removed.
- `<PhilosophyCard />` was removed from `<main>`.
- The order is now: `Bio`, `ReadingCards`, `TileList articles` (limit 5),
  `NewsletterCard`, `TileList projects`.
- The comment above it now says: after the bio, his writing (short stories,
  novels, series and the Rakibulism philosophy), then the articles, the
  newsletter, and the projects.

### 2.5 `src/lib/markdown.ts` (the agent and markdown version of the homepage)

The separate `## {philosophy.label}` heading and its blank lines were
removed. The Rakibulism line now sits under `## {reading.label}` as the
fourth item, matching the page.

Served at `/markdown/{locale}`, `/markdown/en` now gives:

```
## My writing

- [Short stories](https://rakibulism.space/stories) — Stories from life, each read in one sitting.
- [Novels](https://rakibulism.space/novels) — Fiction in English and Bangla, free to read.
- [Series](https://rakibulism.space/series) — Long ideas, written one chapter at a time.
- [Rakibulism](https://rakibulism.space/rakibulism) — The philosophy of being yourself.
```

### 2.6 `src/components/home/ReadingCards.tsx`

There is a full copy in `ReadingCards.snapshot.tsx`.

**The cards array (in order):**

| # | key | href | text from | art |
|---|---|---|---|---|
| 1 | `stories` | `/stories` | `t.stories` | `<StoriesSectionCover />` |
| 2 | `novels` | `/novels` | `t.novels` | `<NovelsSectionCover />` |
| 3 | `series` | `/series` | `t.series` | `<SeriesSectionCover />` |
| 4 | `rakibulism` | `/rakibulism` | `dict.home.philosophy` | `<RakibulismSectionCover />` |

Here `t = dict.home.reading`. Each href goes through
`localeHref(locale, …)`.

**Other changes in this file:**
- **The `wide` flag on Series was removed**, together with its
  `sm:col-span-2`. All four cards are equal.
- **The grid** (unchanged): `grid w-full grid-cols-1 gap-4 sm:grid-cols-2`.
  So the cards sit 16 px apart: one column below 640 px, two columns above.
- **The wrapper** (unchanged): `<section id="reading" className="w-full
  scroll-mt-8">`, then `RevealOnScroll` (`flex w-full flex-col items-start
  gap-4`). The heading is
  `<h2 className="text-[16px] leading-[1.4] tracking-[-0.32px] text-ink-muted">`.

**`Card`:**
- It is no longer exported. `PhilosophyCard` was its only other user.
- Its unused `className` prop was removed.
- Its stale comment ("Shared with the philosophy card") was removed.
- The link classes are now:
  `group flex w-full flex-col overflow-hidden rounded-xl border border-line-strong bg-paper-raised transition-colors hover:border-line focus-visible:border-line`
- The cover area classes are now:
  `relative flex h-44 w-full items-center justify-center overflow-hidden border-b border-line-strong bg-paper-sunken text-ink-faint`
  - `h-44` is 176 px.
  - The art inside sits in `<span aria-hidden className="contents">`.
- The text area (unchanged): `flex flex-col items-start gap-1 p-4`.
  - Title: `h3`, `text-[18px] font-medium leading-[1.3] text-ink`.
  - Description: `text-[14px] leading-[1.4] text-ink-muted`.

**Border tokens.** `border-line-soft` became `border-line-strong`, on both
the card edge and the line under the cover. Values from
`src/app/globals.css`:

| Token | Light | Dark |
|---|---|---|
| `line-soft` (before) | #f2f2f2 | #222222 |
| `line-strong` (now) | #e5e5e5 | #262626 |
| `line` (on hover or focus) | #dddddd | #2e2e2e |

**Hover:** only the border colour changes (`transition-colors`). Nothing
moves. All `group-hover:` transforms that were inside the covers are gone.

**Surfaces** (unchanged):

| Token | Light | Dark |
|---|---|---|
| `paper-raised` (card) | #ffffff | #1c1c1c |
| `paper-sunken` (cover area) | #f9f9f9 | #232323 |

### 2.7 `src/components/home/SectionCovers.tsx`: rewritten

There is a full copy in `SectionCovers.snapshot.tsx`. The hand-drawn line
art was replaced by the glass style of the project icons.

**Size.** `const svg = "h-28 w-auto"`.
- `h-28` is **112 px tall**. With `viewBox="0 0 48 24"`, the art is
  **224 px wide**.
- That is 112 of the 176 px cover height (64%), so it has air like the
  icons in their tiles. At `h-36` it nearly touched the edges.

**`GlassCover`** has the props `id` plus these layers, each a `string[]` of
path data:
- `dark` (optional)
- `ring` (optional)
- `seen` (optional)
- `glass` (required)
- `front` (optional)
- `label` (optional)

**Its `<defs>`.** All ids are prefixed with the cover id, so the four covers
never clash.

| Id | Kind | Exact content |
|---|---|---|
| `{id}-dark` | linearGradient `x1=0 y1=0 x2=0 y2=1` | `#575757` → offset 1 `#151515` |
| `{id}-glass` | linearGradient `0,0 → 0,1` | `#e3e3e5` opacity 0.6 → offset 1 `#bbbbc0` opacity 0.6 |
| `{id}-rim` | linearGradient `0,0 → 0,1` | `#fff` → offset **0.58** `#fff` opacity 0 |
| `{id}-blur` | filter, `filterUnits="userSpaceOnUse"`, x −10, y −10, 70 × 45 | `feGaussianBlur stdDeviation="2"` |
| `{id}-cut` | mask, `maskUnits="userSpaceOnUse"`, the same box | white rect, plus each glass path in `#000` |
| `{id}-in` | clipPath | each glass path |

The gradients use the default `objectBoundingBox` units, so each shape gets
the gradient over its own height, as in the icons.

**Draw order:**
1. `<g mask=cut>`: `dark`, then `ring`, both filled with `{id}-dark`.
2. `<g clipPath=in>`:
   1. `<g filter=blur>`: `dark`, then `seen`, filled with `{id}-dark`;
   2. for each glass: a path filled with `{id}-glass`, then the same path
      with `fill="none" stroke={id}-rim strokeWidth="1.5"`. The clip halves
      it to a 0.75 inner rim.
3. `front`, filled with `{id}-dark`.
4. For each label: a path filled `#3a3a3a`, then the same path filled with
   `{id}-glass`. Labels have no rim.

The `<svg>` carries `aria-hidden`. The card's link text names the section.

**The four covers.** These are all on the 48 × 24 canvas. Corners use
`rpoly` (k = 0.72, radius capped at 45% of each edge). Ellipses use
`smoothclosed` with 36 samples. Source: `scripts/glass.py`.

#### Stories

Dark:
- Cover (r 2.2), a hexagon:
  `(9.5,7.5) (24,10.2) (38.5,7.5) (38.5,19.5) (24,22.6) (9.5,19.5)`

Glass:
- Left page (r 2.0): `(11.5,4.2) (23.1,6.8) (23.1,20) (11.5,17.4)`
- Right page (r 2.0): `(24.9,6.8) (36.5,4.2) (36.5,17.4) (24.9,20)`
- The gap at the spine is 1.8.

#### Novels

All three books stand on y = 21.5.
- Dark: `rect(12,2.5 → 21,21.5)`, r 2.4.
- Glass: `rect(19.5,5 → 28,21.5)`, turned −13° about (28, 21.5), r 2.2.
- Front: `rect(26.2,8 → 35.5,21.5)`, r 2.4.
- Label: `rect(28.4,10.6 → 33.3,14.2)`, r 1.2.

#### Series

Three equal 11 × 15 pages, each r 2.6, stepped (+6, +3):
- Dark: `rect(12.5,1.5 → 23.5,16.5)`
- Glass: `rect(18.5,4.5 → 29.5,19.5)`
- Front: `rect(24.5,7.5 → 35.5,22.5)`

#### Rakibulism

The person, at cx 16.5 and scale 1:
- Dark head: an ellipse at (16.5, 5.8) with r 3.3.
- Dark shoulders (r 2.2), with points `cx ± (6.6, 6.2, 3.6, 0)` at
  y `21.5, 17, 13.6, 12.9`.

The mirror:
- Ring: the frame ellipse at (31.5, 12), 7.6 × 10.6.
- Glass: an ellipse at (31.5, 12), 6.3 × 9.3.
- Seen: the person again at cx 31.5, scale 0.78 (shoulders r 1.8).

**The rule that ties them together:** the path strings in
`SectionCovers.tsx` are exactly the strings `glass.py` generates.
`python3 scripts/glass.py check` must print
`SectionCovers.tsx matches glass.py`.

### 2.8 `.claude/skills/glass-style/`: new

This folder. It goes in the same PR, so the recipe lands on `main` with the
covers.

---

## 3. How it was checked (2026-12-16, on the worktree)

| Check | Result |
|---|---|
| `npx tsc --noEmit -p .` | pass |
| `npx eslint --max-warnings 0 src/components/home src/app/[locale]/page.tsx src/lib/i18n` | pass |
| `npm test` (vitest) | **25 files, 280 tests passed** |
| `npx prettier --check` on the changed files | `ReadingCards.tsx`, `SectionCovers.tsx` and `page.tsx` pass. `markdown.ts`, `types.ts` and all 10 locale files warn, but on lines this branch didn't touch. `main` gives exactly the same warnings (`markdown.ts` lines 248, 283 and 345, plus 11 i18n files). `npm run check` doesn't run prettier, so they were left alone. |
| `python3 scripts/glass.py check` | `SectionCovers.tsx matches glass.py` |
| Preview `/` at 1280 × 800, light | Heading "My writing". 4 links in order `/stories /novels /series /rakibulism`. All have `border-line-strong`. Every cover SVG is 112 px tall. No `#philosophy` section. |
| Preview `/bn` at 375 × 812 | Heading "আমার লেখা". The grid is one column (343 px). No sideways scroll. |
| Preview, dark mode via the sidebar (then set back to System) | All four covers read. Dark tops stand off #232323; the bottoms sink in slightly, as with the article icons. |
| `GET /markdown/en` | 200. "## My writing" with 4 links, Rakibulism last (shown above). |

---

## 4. Still to do, in this order

1. **The full check.** Run `rm -rf .next && npm run check`. It runs the
   typecheck, lint, tests and the production build.
   - Stop the 3458 preview first, because removing `.next` breaks it.
   - It was not run yet so the preview could stay up for him.
2. **Commit.** All 16 files plus `.claude/skills/glass-style/`, on
   `home-heading-stories`.
   - The message ends with
     `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
3. **Push and open the PR.**
   - Its body says what changed and what was checked, from section 3 here.
   - It ends with `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
4. **Review.** Claude reviews its own full diff. There is no Codex review.
5. **Merge only when he says "merge".** Then:
   - squash-merge;
   - delete the branch;
   - remove the worktree;
   - stop the 3458 server;
   - sync `main`.

---

## 5. How to rebuild this from nothing

If it were ever lost:

1. Create the worktree:
   `git worktree add ../rakibulism.space-<name> -b <branch> origin/main`
2. Apply sections 2.1–2.6 above by hand. They are small and exact.
3. Rebuild the covers:
   1. Copy `references/SectionCovers.snapshot.tsx` to
      `src/components/home/SectionCovers.tsx`. Or write `GlassCover` from
      section 2.7 and fill each cover with
      `python3 .claude/skills/glass-style/scripts/glass.py props <name>`.
   2. Run `glass.py check`.
4. Preview with `npx next dev -p <free port>` from the worktree. Check
   everything in section 3, including dark mode through the sidebar.
5. Get his OK on the preview, then follow section 4.
