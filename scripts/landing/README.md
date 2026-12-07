# Landing asset generation

A hand-run, offline-optional pipeline that turns a brand configuration and a
page manifest into the art a landing needs: full-bleed backgrounds, card
key-art, transparent icons, SVG diagrams, AVIF sidecars, Open Graph cards and
the favicon/app-icon ladder. It is the same pipeline the frontend kit ships;
copy this directory into a frontend project when you need it.

Generation is **not** part of a build or CI gate: it calls an image model, it is
non-deterministic, and it is versioned by filename. Everything downstream
(importing the assets, the manifest, the components) is ordinary frontend code.

## Copy it into a project

```bash
cp -R scripts/landing <your-project>/scripts/landing
```

The defaults assume a Vite/Next-style project:

| Path | Default | Override |
| --- | --- | --- |
| project root | two levels above this file | `LANDINGS_ROOT` |
| generated assets | `<root>/public/assets/landings` | `LANDINGS_ASSETS` |
| manifest | `landings.toml` next to the scripts | `LANDINGS_MANIFEST` |

## Dependencies

```bash
# from the project root, one time
python3 -m venv scripts/landing/.venv
scripts/landing/.venv/bin/pip install -r scripts/landing/requirements.txt
```

`pillow` (WebP/JPEG compression and AVIF) and `vtracer` (SVG diagrams) are only
needed for the stages that use them; the config, naming and manifest checks run
with the standard library alone.

## Configure

`landings.toml` is the single source of truth:

- `[brand]` - name, colors, palette prose, isotype and logotype paths. The
  scripts never hardcode a color; a second product changes one file.
- `anchor` and `anchor_prompt` - the one style plate the set pins to. It must
  be texture, not a hero: a shaped anchor gets copied by the model.
- `[pages.<page>]` - optional `hero` + `hero_prompt`, `bands` and `cards`.
  Every output name ends in `-vN`; regenerate by bumping the version, never by
  overwriting.

## Run

```bash
python3 scripts/landing/landings-gen.py --dry-run   # plan only, spends nothing
python3 scripts/landing/landings-gen.py             # generate missing assets
python3 scripts/landing/landings-avif.py            # AVIF sidecars + manifest
python3 scripts/landing/landings-optimize.py        # recompress in place (pre-deploy)
python3 scripts/landing/test_landings.py            # offline logic checks
```

Auth for the image backend, first match wins: Vertex (gcloud or a service
account via `LANDINGS_VERTEX_SA`) -> `GEMINI_API_KEY` -> `~/.claude/settings.json`
-> `~/.config/nanobanana/key`.

## Output contract

The app reads `public/assets/landings/manifest.json`, never hand-written paths:

```json
{
  "landing-v1": {
    "webp": "web/landing-v1/bg.webp",
    "avif": "web/landing-v1/bg.avif",
    "width": 1920,
    "height": 1080,
    "alt": ""
  }
}
```

- backgrounds: `web/<name>/bg.webp` (16:9, decorative, `alt=""`)
- cards: `images/<page>/im-<name>.webp` (3:2, meaningful `alt` from the page
  locale)
- icons: `icons/<page>/ic-<name>.png` (transparent, 128px)
- diagrams: `svg/<page>/sv-<name>.svg`
- social: `og-<slug>.jpg` (1200x630)

Serve the AVIF first with a WebP fallback, reserve the dimensions before load
(no CLS), and reference everything through the manifest. The React rules for
consuming these assets live in `skills/react-best-practices` (section 14) and
`examples/landing-assets.md`.
