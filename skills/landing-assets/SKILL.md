---
name: landing-assets
description: >-
  Generate the brand art a landing page needs - full-bleed backgrounds, card
  key-art, transparent icons, SVG diagrams, AVIF sidecars, Open Graph cards and
  the favicon ladder - from a brand config and a page manifest, then wire the
  result through a manifest instead of hand-written paths. Use whenever the user
  asks for landing backgrounds, hero art, card images, OG images, icons, favicon
  ladders, or "generate the images for this landing", or when a landing looks
  flat because it ships no art. Pairs with react-best-practices section 14
  (images, CLS, brand tokens) and the facta frontend handbook.
---

# Landing assets

Generate the art a landing needs without a designer and without hardcoding a
color: a brand config drives every prompt, a page manifest declares every
asset, and the application consumes the generated `manifest.json` instead of
path strings.

## When to use it

- A landing has sections but no backgrounds or card images.
- The brand changes and the art has to follow without editing components.
- A new page needs a hero, bands, key-art per card, icons or an OG image.
- You are porting a landing and need the same visual material, not a screenshot.

## The contract

1. **Brand is config.** Colors, isotype and palette prose live in
   `landings.toml` `[brand]`; the scripts never hardcode a hex.
2. **One style plate anchor.** Generate the anchor first, with no reference:
   texture only, no subject, no shape, no focal point. Everything else pins to
   it so the set coheres. A shaped anchor gets copied by the model across pages.
3. **One page block per landing.** `[pages.<page>]` declares an optional hero,
   bands and one card per named element. Every output name carries `-vN`:
   regenerate by bumping the version, never by overwriting.
4. **Dedup before spending.** Validate names (`-vN`) and duplicate prompts
   before any API call; the filesystem is the cache and a re-run resumes.
5. **The manifest is the app contract.** The generator writes
   `public/assets/landings/manifest.json`; components resolve assets through it,
   never through hand-written paths.
6. **Generate by hand.** This is not a build step or a CI gate: it calls an
   image model, it is non-deterministic, and it is versioned by filename.

## Workflow

1. **Inventory the page.** Read the screen in JSX order: each section, each
   card, its geometry. Do not guess from the name.
2. **Write prompts from the concept.** One hero, one band per section, one
   key-art per named card, in the page material. Keep the palette out of the
   prompt prose: the `[brand]` block injects it.
3. **Configure** `scripts/landing/landings.toml`: `[brand]`, `anchor` +
   `anchor_prompt`, `[pages.<page>]`.
4. **Plan, then generate:**
   ```bash
   python3 scripts/landing/landings-gen.py --dry-run   # no spend
   python3 scripts/landing/landings-gen.py             # missing assets only
   python3 scripts/landing/landings-avif.py            # AVIF + manifest
   python3 scripts/landing/test_landings.py            # offline checks
   ```
5. **Wire the app** with `SmartImage` / `Backdrop` / `CardImage`: AVIF first
   with a WebP fallback, dimensions reserved before load (no CLS), decorative
   backgrounds `alt=""` + `aria-hidden`, content cards a real localized `alt`.
6. **Verify**: manifest keys resolve, every generated file ends `-vN`, the
   landing renders with no layout shift, and a broken image falls back to a
   brand-tinted surface, not the browser icon.

## Output contract

| Asset | Path | Notes |
| --- | --- | --- |
| Background | `web/<name>/bg.webp` (+ `.avif`) | 16:9, decorative |
| Card key-art | `images/<page>/im-<name>.webp` | 3:2, meaningful alt |
| Sheet hero | `images/<page>/im-modal-<key>-v1.webp` (+ `.avif`) | 1200x480, 10:4, wide full-bleed centered subject |
| Icon | `icons/<page>/ic-<name>.png` | transparent, 128px |
| Diagram | `svg/<page>/sv-<name>.svg` | vector, composed |
| Social | `og-<slug>.jpg` | 1200x630 |
| Favicons | `public/icons/icon-*.png`, `favicon.ico` | from the isotype |

The scripts, dependencies and copy-in instructions live in
`scripts/landing/README.md`. The React rules for consuming the output
(manifest, AVIF/WebP, alt, CLS, brand tokens) are in `react-best-practices`
section 14 and `examples/landing-assets.md`.

### Product sheet contract

- The sheet is `max-width: 40rem`, built on Motion + the focus-trap primitive,
  never a sheet library.
- The hero is a native 10:4 `im-modal-<key>-v1` (1200x480), full-bleed outside
  the padded content; the 3:2 card art is never CSS-cropped to 10:4.
- Copy order: hook -> value -> proof, `description` fallback; Close always,
  View more when `href` (`target="_blank" rel="noopener noreferrer"`), Buy only
  when `contact` is passed.
