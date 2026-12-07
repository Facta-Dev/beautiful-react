---
paths:
  - "skills/**"
  - "examples/**"
  - "lints/**"
---

# React app rules

Binding (read before editing here):
[`PLAYBOOK_FRONTEND.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_FRONTEND.md)
and `skills/react-best-practices/SKILL.md`.

- Stack: React 19 functional components + TypeScript, plain CSS variables (no
  Tailwind), Motion, D3 (math only). No second framework, router, state
  manager, CSS system or component library.
- Layering is enforced, not conventional: View -> ViewModel -> SDK (see
  `skills/react-best-practices/SKILL.md` section 6). `lints/eslint.config.mjs`
  carries the layer walls as `no-restricted-imports`; when the skill and the
  config disagree, the config wins.
- Design tokens: radius, motion, elevation, focus ring and status colors are
  declared once as CSS variables; components reference variables, never
  literals (`skills/react-best-practices` sections 14-15,
  `examples/theme-tokens.md`).
- Images: AVIF/WebP via `<picture>` with reserved `width`/`height` (no CLS),
  `loading="lazy" decoding="async"` below the fold, and a `SmartImage`
  fallback (`skills/react-best-practices` section 14, `examples/smart-image.md`).
- Charts render SVG declaratively; D3 is math only (no
  `d3-selection`/`d3-axis`/`d3-transition`). Pair a chart with a
  `ChartTooltip`, a `ChartEmpty` and an `sr-only` `ChartDataTable`
  (`examples/d3-chart.md`).
- Motion wraps in `MotionConfig reducedMotion="user"`; animate only
  `transform`/`opacity`.
- i18n: per-page `{page}_{lang}.json` resolved by a page loader with a
  `defaultLang` fallback (`skills/react-best-practices` section 14,
  `examples/per-page-i18n.md`).
- Gates: the drop-in lint config is proven to fire (`scripts/check-lints.sh`);
  examples are reviewed against the same contract (`scripts/check-examples.py`).
