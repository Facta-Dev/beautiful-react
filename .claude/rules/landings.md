---
paths:
  - "scripts/landing/**"
  - "skills/landing-assets/**"
  - "examples/landing-assets.md"
---

# Landing asset pipeline rules

Binding (read before editing here):
[`PLAYBOOK_FRONTEND.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_FRONTEND.md),
`skills/landing-assets/SKILL.md` and `scripts/landing/README.md`.

- The asset pipeline is `scripts/landing/` (`landings-gen.py` +
  `landings-avif.py` + the per-asset scripts) driven by
  `scripts/landing/landings.toml`. Generate through the pipeline; never
  hand-edit a generated asset or add a second generator.
- Brand is config: colors, palette prose and the anchor live in the `[brand]`
  block of `landings.toml`; no script hardcodes a hex or product copy. The
  anchor is generated first with `--no-ref`; every other asset pins to it.
- Every output name carries `-vN`; regenerate by bumping the version, never by
  overwriting. `landings-gen.py --dry-run` plans with no spend; the runner
  skips existing assets.
- The manifest is the app contract: the generator writes
  `public/assets/landings/manifest.json`; the UI resolves assets through a
  manifest, never hand-written paths (the `skills/landing-assets` output
  contract).
- `python3 scripts/landing/test_landings.py` is the offline pipeline test.
  Generation is hand-run and non-deterministic (calls an image model): it is
  never a CI step. No secrets, tokens or production data in a prompt, script
  or generated asset.
