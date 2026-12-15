# Changelog

All notable changes to this project are listed here. Versions follow
[Semantic Versioning](https://semver.org/), and the version lives in
`.claude-plugin/plugin.json`.

## 2026-12-14

### Added

- Added `client/design-critique-reviewer` to the reviewer kit: a Facta-Dev
  customization of the ei2
  [`specialist-design`](https://facta.dev/products/ei2) design-methodology
  audit mode (MIT), re-anchored to this pack's accessibility, token and
  sheet contracts; provenance recorded in
  `.claude/agents/client/CREDITS.md`.

### Changed
- Updated the cross-repo registry to the twenty-one implementations:
  `beautiful-devops-cli`, `beautiful-devops-extension`, and
  `beautiful-devops-mobile` joined the Siblings list, and the 1:n counts in
  `README.md` and `.claude/rules/playbooks.md` now read twenty-one. The kit
  count and this pack's skill shape are unchanged.
- Synced `scripts/hooks/cost-sync.sh` and `knowledge-sync.sh` to the canonical
  playbook versions (cost-sync serializes its read-merge-write; knowledge-sync
  uses a portable mkdir lock) and ignored the cost-sync sidecar files
  (`.claude/.costs.json.lock` and the PID-unique temp file beside
  `costs.json`) so the serialized writer never shows untracked noise.
- Addressed the Open Code Review findings: keep the alpha-composited layer in
  `og-share-images.py`, XML-escape SVG labels in `landings-svg.py`, prefer
  Vertex only when an endpoint is configured, and degrade gracefully in
  `check-examples.py` when the `tsc` probe times out.
- Established the changelog convention: every change to this repository ships a dated entry here in the same change; README.md carries the synthesis and link.

## [0.2.1] - 2026-12-06

### Added
- `scripts/landing/`: a generic, hand-run brand-asset pipeline (backgrounds,
  card key-art, icons, SVG diagrams, AVIF, OG images, favicon ladder) with a
  `landings.toml` brand/page manifest, a generated `manifest.json` contract and
  offline logic tests. Copy it into a frontend project; it is never a build or
  CI step.
- `skills/landing-assets`: how to inventory a landing, write the prompts,
  generate, and wire the manifest into `SmartImage` / `Backdrop` / `CardImage`.
- Contract tests for the pipeline and its `-vN` naming rule.

## [0.3.1] - 2026-12-06

### Added
- `.claude/`: path-scoped frontend/landing/URL/security rules, the
  landing-reviewer and react-performance-reviewer agents, and the
  premium-landing skill + command, adapted to this pack's React 19 + Vite 7
  implementation. No plugin-component skills were copied.

## [0.3.2] - 2026-12-06

### Added
- `scripts/landing/landings-optimize.py`: idempotent pre-deploy recompression
  (bands q35, cards q65, heroes untouched) in the landing pipeline.

## [0.3.3] - 2026-12-06

### Added
- Deploy handoff to `beautiful-devops-frontend`: one environment-agnostic
  build, sealed and configured by the deploy contract.

## [Unreleased]

## [0.3.4] - 2026-12-14

Released with this date's content: see the details below.


- Added an Open Code Review (`ocr`) pre-pass to the `review` skill: `ocr delegate preview|rule` selects the reviewable files and seeds the rule set, and a native `ocr review --model <tier>` pass can fold its line-level findings into the verdict.
- Added the product-sheet modal and premium-landing contract: a bottom sheet on
  Motion + the focus-trap primitive with a native 10:4 `im-modal-<key>-v1` hero
  (never the 3:2 card art CSS-cropped), hook -> value -> proof copy order, and
  Close/View more/Buy semantics. New `examples/product-sheet.md`, a sheet-hero
  row + product-sheet bullets in the `landing-assets` skill, and
  `tests/contracts/test_product_sheet.py` (rel noopener, 10:4 aspect, card-key
  to modal-key parity).

- Added the deino-driven declarative chart model and its guards: React renders
  SVG and d3 is math-only (`d3-selection`/`d3-axis`/`d3-transition` banned in
  views), `getComputedStyle` reads banned in views, and the hex rule extended
  to `rgb()`/`hsl()` and SVG `fill`/`stroke` literals. New examples
  (`chart-empty-and-table`, `theme-tokens`) and sharpened `d3-chart`,
  `pagination` (windowed chips + `aria-current`), and `landing-assets` (baked
  scrim + dissolve/hover).

- Aligned the skills and lints with `PLAYBOOK_FRONTEND` v2: per-page
  `{page}_{lang}.json` i18n, the brand manifest/tokens/isotype contract, D3
  lifecycle, Motion, accessible modals, image CLS, pagination/URL sync, and a
  `no-restricted-syntax` lint that rejects hardcoded hex colors in Views and
  components. Added six worked examples (`landing-assets`, `d3-chart`,
  `accessible-modal`, `pagination`, `per-page-i18n`, `smart-image`).

- Added [`beautiful-devops`](https://github.com/Facta-Dev/beautiful-devops) as the fifteenth implementation; the series now reads fifteen implementations in the README and routing rule. The kit count stays thirteen.

- Added [`beautiful-mcp`](https://github.com/Facta-Dev/beautiful-mcp) as the fourteenth implementation; the series now reads fourteen implementations in the README and routing rule. The kit count stays thirteen.

- Documented the pre-code design contract ([`PLAYBOOK_BLUEPRINT.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_BLUEPRINT.md)) in the routing rule and README; corrected the series count to thirteen.

### Added

- **Three skills for React 19 + TypeScript.** `react-best-practices` steers
  new code toward function components and composition, hooks discipline,
  one discriminated union per screen, derived state instead of mirrored
  state, and the unbreakable View → ViewModel → SDK layer contract.
  `react-review` reviews a component, hook, feature folder, or diff, ranks a
  broken architecture contract above everything, and shows a concrete fix for
  every finding. `react-port` ports Vue, Svelte, Angular, jQuery, vanilla
  JavaScript, or class components to React 19 with the same behavior, porting
  the original tests first and writing a `PORTING.md`.
- **A drop-in ESLint config.** `lints/eslint.config.mjs` (ESLint 9 flat
  config + typescript-eslint 8, strictTypeChecked) turns the architecture
  contract into red-on-save output: `no-restricted-imports` keeps the View off
  the SDK, the ViewModel off `react-dom`/`react-native`/`chrome`, and the SDK
  off React. Hooks rules, accessibility rules, promise discipline, and the
  silencing requirements are pinned as errors.
- **Proof that every rule fires.** `lints/check/` holds one deliberate
  violation per rule plus a clean file, and `scripts/check-lints.sh` runs
  eslint and tsc over both, bounded and with stderr surfaced.
- **A skill validator, an example compiler, and a test suite.**
  `scripts/check-skill.py` checks frontmatter, links, eval cases, and the
  plugin manifests; `scripts/check-examples.py` compiles every `ts` block in
  the skills and docs; `tests/` covers the unit, contract, integration, and
  CI-gate layers.
- **A worked review.** `examples/review-inventory.md` shows the report shape
  and the architecture-first ranking on a small inventory screen.
- **Four failure-mode rules from a production console.** Guards redirect once
  per mount (a `Navigate` component re-firing while a lazy target loads
  livelocks the renderer), one query key can only hold one data shape (a
  single-page query poisons an infinite query on the same key), a run-once
  effect must not lose its async result to StrictMode's remount, and an
  import-boundary gate must ban package subpaths (`^pkg(\/|$)` in custom
  gates).

[Unreleased]: https://github.com/Facta-Dev/beautiful-react/compare/v0.3.4...HEAD
[0.3.3]: https://github.com/Facta-Dev/beautiful-react/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/Facta-Dev/beautiful-react/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/Facta-Dev/beautiful-react/compare/v0.3.0...v0.3.1
[0.2.1]: https://github.com/Facta-Dev/beautiful-react/compare/v0.2.0...v0.2.1
[0.3.4]: https://github.com/Facta-Dev/beautiful-react/compare/v0.3.3...v0.3.4
