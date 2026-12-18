---
name: nextjs-env-favicon
description: Give a Next.js app a different browser-tab favicon in local development, Vercel preview deploys and production, so a localhost or preview tab is never mistaken for the live site. Uses one next.config rewrite keyed on VERCEL_ENV — no extra routes, a no-op in production. Covers the trap that makes the usual one-liner silently do nothing (a plain rewrite array runs after public files), app/icon.svg outranking /favicon.ico, the safe fallback when VERCEL_ENV is unset, and how to verify all three environments. Use when asked for dev/preview/prod favicons, environment-specific tab icons, "different favicon on localhost", or to tell tabs apart in Next.js.
version: 1.0.0
tags: [nextjs, vercel, favicon, environments, dx]
inputs:
  - name: project
    description: The Next.js project to change (App Router or Pages Router).
    required: true
  - name: brand_mark
    description: The current favicon or logo the dev and preview variants are derived from.
    required: false
author: rakibulism
author_url: https://rakibulism.space
---

# Per-environment favicon (Next.js + Vercel)

Prod, preview and localhost open as three identical tabs, and sooner or later
someone stares at prod wondering why their change didn't apply. The fix: one
favicon per environment, swapped by a rewrite that only exists outside
production.

Verified on Next.js 16.4 (Turbopack dev, `next build` + `next start`). Read the
project's own `node_modules/next/dist/docs/` rewrites page first if its Next.js
version is far from that.

## 1. Files

Put three icons in `public/`, same mark, different ground colour so the
difference reads at 16 px:

```
public/favicon.ico              # production (the real brand icon)
public/favicon.preview.ico      # Vercel preview deploys
public/favicon.development.ico  # local next dev
```

The file names must match the `VERCEL_ENV` values (`production`, `preview`,
`development`) — the rewrite builds the path from them.

If the favicon currently lives at `app/favicon.ico`, it can stay there (the
rewrite still wins, tested), but moving it to `public/` keeps all three side by
side. Only one of the two may exist.

## 2. The rewrite

```ts
// next.config.ts
import type { NextConfig } from "next";

// VERCEL_ENV is set on Vercel for every build. Off Vercel it is unset:
// `next dev` falls back to development, everything else to production.
const env =
  process.env.VERCEL_ENV ??
  (process.env.NODE_ENV === "development" ? "development" : "production");

// [path the browser asks for, file stem, extension]
const icons = [["/favicon.ico", "favicon", "ico"]] as const;

const nextConfig: NextConfig = {
  async rewrites() {
    if (env === "production") return [];
    return {
      beforeFiles: icons.map(([source, stem, ext]) => ({
        source,
        destination: `/${stem}.${env}.${ext}`,
      })),
      afterFiles: [],
      fallback: [],
    };
  },
};

export default nextConfig;
```

If the config already has `rewrites()`, merge into it: keep its rules, add
these to `beforeFiles`. If it returns a plain array, that array becomes
`afterFiles`.

## 3. Traps (each one tested)

**Trap 1 — a plain array does nothing.** `return [{ source: "/favicon.ico", … }]`
is an `afterFiles` rewrite, and Next.js checks `afterFiles` only *after* public
files. `public/favicon.ico` exists, so it is served and the rewrite never runs —
no error, prod icon everywhere. It must be `beforeFiles`.

**Trap 2 — `app/icon.*` outranks `/favicon.ico`.** If the app has
`app/icon.svg` (or `icon.png`), Next.js emits
`<link rel="icon" href="/icon.svg?…" type="image/svg+xml">` and browsers show
*that* in the tab, so swapping only `/favicon.ico` changes nothing visible. Find
every icon the page links:

```bash
ls app/favicon.* app/icon.* app/apple-icon.* public/favicon* public/icon* 2>/dev/null
grep -rn "icons" app/layout.* 2>/dev/null   # metadata.icons pointing elsewhere
```

and give each one its variants plus an entry in `icons`:

```ts
const icons = [
  ["/favicon.ico", "favicon", "ico"],
  ["/icon.svg", "icon", "svg"],   // public/icon.preview.svg, public/icon.development.svg
] as const;
```

The rewrite matches the path and ignores Next's `?hash` query, so it works on
generated `app/icon.svg` routes too (tested). Skip `apple-icon` — it is for
home-screen installs, not tabs.

**Trap 3 — unset `VERCEL_ENV` must mean production.** Off Vercel (Netlify,
Docker, `next build` locally) `VERCEL_ENV` is undefined. Testing
`VERCEL_ENV !== "production"` would ship the dev icon to a live site. The
fallback above only picks development under `next dev` (where Next sets
`NODE_ENV=development`); every ambiguous case lands on production, which is the
safe failure.

**Trap 4 — `.env.local` feeds the config.** Next loads `.env*` before
`next.config`, so a `VERCEL_ENV` there wins (tested). `vercel env pull` writes
`VERCEL_ENV="development"` — correct. A file pulled with
`--environment=preview` or `production` makes localhost show that icon; fix the
file, not the config.

**Not a trap — caching.** Next serves `public/` with `Cache-Control: public,
max-age=0`, and the three environments are different origins, so their favicons
never collide in the browser. When iterating on one origin, open
`/favicon.ico` directly or hard-reload; Chrome keeps its own favicon cache.

## 4. Making the variants

Derive dev and preview from the production mark: same glyph, a different solid
ground per environment (for example the brand colour for prod, an inverted
or neutral ground for dev and preview). Don't add text — nothing is legible at 16 px. Keep the SVG
source next to the PNG/ICO outputs. Rasterizing tips (SVG intrinsic-size and
`display-p3` fill traps, pixel checks) are the same as in the Expo version of
this recipe, `expo-env-favicon-title`, if it is installed.

## 5. Verify all three environments

Checking one environment is how Trap 1 survives. Compare bytes, not filenames:

```bash
# development
npx next dev -p 3999 &      # or the project's preview server
curl -s localhost:3999/favicon.ico | cmp - public/favicon.development.ico && echo dev OK

# preview
VERCEL_ENV=preview npx next build && npx next start -p 3998 &
curl -s localhost:3998/favicon.ico | cmp - public/favicon.preview.ico && echo preview OK

# production
VERCEL_ENV=production npx next build && npx next start -p 3998 &
curl -s localhost:3998/favicon.ico | cmp - public/favicon.ico && echo prod OK
```

Repeat for each extra entry in `icons` (read its `href` from the page's
`<link rel="icon">`). Stop the servers afterwards. Then look at the real tab on
a preview deploy once.

## Checklist

- [ ] Three files per icon in `public/`, named `<stem>.<VERCEL_ENV>.<ext>`
- [ ] Rewrite is in `beforeFiles`, not a plain array
- [ ] Every icon the page links (`app/icon.*`, `metadata.icons`) is covered
- [ ] `env` falls back to production unless `NODE_ENV === "development"`
- [ ] Existing `rewrites()` kept and merged
- [ ] Bytes compared in dev, preview and production builds
