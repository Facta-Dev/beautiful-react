# Credits

Provenance for agents in this directory that are adapted from external
methodologies, in the same convention as the adapted skills' `CREDITS.md` files
(see `.claude/skills/*/CREDITS.md`). One row per adapted agent.

| Artifact | Source | License | Customization |
|---|---|---|---|
| `design-critique-reviewer.md` | ei2 package [`specialist-design`](https://facta.dev/products/ei2) — the "Specialist Design — Design-Role Family Archetype" methodology, applied-audit mode | MIT (Facta Knowledge Database) | Facta-Dev kept the source methodology — foundation-first systems thinking, the 0–3 lens-fit scoring with 1–3 highest-fit lenses and no stacking, the Present/Fabricated/Absent triage with quoted evidence and effect, the no-fabricated-numbers guardrail and the accessibility-not-bolted-on default — and re-anchored every example to this pack's contract (`react-best-practices` SKILL §3, §9, §10, §14 and §16, the `examples/` artifacts, the `jsx-a11y` lint rules), collapsed the seven design disciplines into five pack lenses, dropped the ei2 plumbing (skills, slash commands, MCP connectors, brand/research/image specialties), and set the findings-list + BLOCK/WARN/INFO + smallest-fix output contract. |

Upstream license (MIT):

> Permission is hereby granted, free of charge, to any person obtaining a
> copy of this software and associated documentation files (the "Software"),
> to deal in the Software without restriction, including without limitation
> the rights to use, copy, modify, merge, publish, distribute, sublicense,
> and/or sell copies of the Software, and to permit persons to whom the
> Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in
> all copies or substantial portions of the Software.
