<p align="center">
  <img src="assets/icon.png" alt="Beautiful React: a cyan atom on a dark field" width="160">
</p>

# Beautiful React

Three standard [Agent Skills](https://agentskills.io) and a lints config that
teach coding agents to write, review, port, and enforce idiomatic React 19 +
TypeScript:

- **`react-best-practices`** loads whenever an agent writes or changes React,
  and steers it toward components, hooks, state, and an architecture that
  survives its second year.
- **`react-review`** reviews existing code — a component, a hook, a feature
  folder, or a diff — and writes a prioritized report where every finding
  cites the rule it breaks and shows the fix.
- **`react-port`** ports Vue, Svelte, Angular, jQuery, vanilla JavaScript, or
  class components to React 19 with the same behavior, porting the original
  tests first so you can prove the two match.
- **`landing-assets`** turns a brand config and a page manifest into the art a
  landing needs - backgrounds, card key-art, icons, SVG diagrams, AVIF, OG
  images - and wires it through a manifest instead of hardcoded paths.
- **`lints/`** is a drop-in ESLint 9 flat config whose layer walls, hooks
  rules, and accessibility rules run in CI.

They work with Claude Code, OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI,
and any other agent that reads the Agent Skills format. Every rule in the
lint config is proven to fire, and every JSX example is reviewed against the
same contract the skills teach.

### Changelog

Every change to this repository is recorded in [CHANGELOG.md](CHANGELOG.md) — Keep a Changelog format, dated entries, newest first (see CLAUDE.md for the convention). Latest, in one line: the sibling registry now reads twenty-one implementations (`beautiful-devops-cli`, `beautiful-devops-extension`, `beautiful-devops-mobile` joined the series); the reviewer kit gained `client/design-critique-reviewer`, a Facta-Dev customization of the ei2 specialist-design methodology (MIT).

## The playbooks

These skills are the runnable, machine-checked enforcement of the
[facta playbooks](https://github.com/Facta-Dev/ai-coding-playbook). Start with
[`PLAYBOOK_MASTER.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_MASTER.md) — the catalog, precedence and
cross-playbook invariants — then read
[`PLAYBOOK_FRONTEND.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_FRONTEND.md) for this stack, and use this repository as
the worked example. The set has the master plus the platform playbooks indexed in the playbook set's README §3,
split into `_PART<n>` files where needed; the repository also ships thirteen
runnable kits (Go, Rust, Node.js, Python, Java, extension, desktop, desktop-electron, React
Native, Android, iOS, frontend, CLI), the model-routing guide and the
instruction-budget tooling. The shared contracts (`PLAYBOOK_URLS.md`,
`PLAYBOOK_TESTS.md`, `PLAYBOOK_SECURITY.md`, `PLAYBOOK_AUDIT.md`,
`PLAYBOOK_CLAUDE_CODE.md`) apply across the series.

This repository is one of the twenty-one implementations of the single playbook
set (the **1:n** series: `ai-coding-playbook` is the 1, the Beautiful
repositories are the n). It implements `PLAYBOOK_FRONTEND.md`; the playbook governs this
repository, and implementation gaps are reported upstream. The rule is in
[`PLAYBOOK_MASTER_PART3.md` §12](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_MASTER_PART3.md).

Before this repository's build, review or port skills run, a system or change is designed under [`PLAYBOOK_BLUEPRINT.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_BLUEPRINT.md): the user-scope `blueprint` skill interviews, locks the stack, and hands off a self-contained bundle naming this repository as the implementation.


## Why

React is easy to start and hard to keep clean. The expensive bugs are rarely
"syntax": they are a component that fetches on its own, a state that is
mirrored from props and drifts, a list keyed by index, a clickable `div`, a
`useEffect` that races itself, or an "architecture" that is a folder name
rather than an enforced dependency graph.

Beautiful React is the contract that catches those before review:

- **One headless core, many frontends.** The View renders; the ViewModel
  holds presentation state; the SDK talks to the backend. The walls are lint
  rules, not suggestions.
- **State is a closed set.** One discriminated union per screen
  (`loading | empty | ready | forbidden | error`), never three booleans that
  can contradict each other.
- **Hooks are correctness.** Rules of hooks and exhaustive dependencies are
  errors, not warnings.
- **Accessibility is part of done.** A clickable `div`, an icon-only button
  without a name, or a form field without a label is a finding, not a
  preference.

## Agent kit (Claude Code)

This repo carries the `frontend` kit plane from
[`ai-coding-playbook`](https://github.com/Facta-Dev/ai-coding-playbook):
`.claude/agents`, `.claude/skills`, `.claude/commands`, and the
`model-routing:ollama` block in `CLAUDE.md`.

Some agents in this pack are Facta-Dev customizations of ei2 methodology
agents (https://facta.dev/products/ei2), used under their MIT license.

Verify or repair the wiring from the playbook checkout:

```
bash ai-coding-playbook/scripts/claude-kit/configure-repo.sh . --kit=frontend --check
```

`configure-repo.sh` is idempotent, never deletes, and backs up
`.claude/settings.json` under `.claude/backups/` before any merge.

## Toolchain

The repository is built and maintained with the same code-intelligence and
token stack as the Beautiful series, installed and wired by
[`ai-coding-playbook`](https://github.com/Facta-Dev/ai-coding-playbook):

| Tool | Role in this repository |
| --- | --- |
| [Archify](https://github.com/tt-a1i/archify) | Generates the repository diagrams in `docs/architecture/` as explorable HTML, typed JSON and SVG exports. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Builds the queryable knowledge graph at `graphify-out/graph.json`; `/graphify` and `graphify query` answer cross-file questions. |
| [CodeGraph](https://github.com/colbymchenry/codegraph) | Indexes symbols into `.codegraph/`; `codegraph explore`, `impact` and `affected` answer structural questions before grep. |
| [RTK](https://github.com/rtk-ai/rtk) | Token-optimized shell proxy: a `PreToolUse` hook rewrites commands and `rtk gain` reports the savings. |
| [Open Code Review](https://github.com/Facta-Dev/open-code-review) | Runs the deterministic review pre-pass: `ocr delegate` selects the reviewable files and rules, and `ocr review` adds line-level findings with a per-run model tier. |
| [claudectx](https://github.com/Horilla/claudectx) | Audits what the context loads and what it costs; `npx claudectx analyze` is read-only. |
| [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp) | Optional second code graph over MCP, with the startup timeouts its large binary needs. |
| [Understand Anything](https://github.com/Egonex-AI/Understand-Anything) | Codebase-comprehension plugin: layers, guided tours and the knowledge-graph dashboard. |
| [claude-code-cli-cost-tracker](https://github.com/Facta-Dev/claude-code-cli-cost-tracker) | Stop-hook accounting: per-model token totals, with USD, land in `.claude/costs.json`. |

`scripts/hooks/knowledge-sync.sh` runs `codegraph sync` and `graphify update`
after an edit and when a response ends; `scripts/hooks/cost-sync.sh` bills the
session. The `memory-ops` rule in `.claude/rules/memory-ops.md` makes the order
explicit: CodeGraph and Graphify before grep, the repository `MEMORY.md` before
re-deriving history. The indexes and the cost file are local to the checkout and
gitignored; nothing here is imported by the product build.

Install reference and the verified versions: [`PLAYBOOK_INSTALL.md` §4.2](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_INSTALL.md#42-code-intelligence-and-token-tools) and the [playbook README §4.4](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/README.md#44-the-ai-toolchain).

## Install

### Claude Code

```bash
/plugin marketplace add Facta-Dev/beautiful-react
/plugin install beautiful-react@beautiful-react
```

### OpenAI Codex and ChatGPT

The repository ships a portable `plugin.json` with the `com.openai` interface
block. Point Codex at the repository, or package it with:

```bash
python3 scripts/package-openai-plugin.py --out beautiful-react.zip
```

### Any agent

Copy `skills/react-best-practices`, `skills/react-review`,
`skills/react-port`, and `skills/landing-assets` into your agent's skills
directory. Each skill is a
`SKILL.md` plus a `references/` digest; no runtime, no network.

## A worked example

Without the skill, an agent writes the shape that compiles and tests fine for
a week:

```tsx
// Without the skill: the fetch, the state mirror, and the a11y hole.
import { useEffect, useState } from "react";

export function LeadList() {
  const [leads, setLeads] = useState([]);
  const [loading, setLoading] = useState(true);
  useEffect(() => {
    fetch("/api/v1/app/funnels/leads")
      .then((r) => r.json())
      .then((data) => { setLeads(data); setLoading(false); });
  }, []);
  return (
    <div>
      {loading && <p>Loading...</p>}
      {leads.map((lead, index) => (
        <div key={index} onClick={() => location.assign(`/leads/${lead.id}`)}>
          {lead.name}
        </div>
      ))}
    </div>
  );
}
```

Problems: the View talks to the network, the URL is hand-written, loading is
a boolean with no error/empty state, the key is the index, and the row is a
clickable `div` with no keyboard behavior.

With the skill, the same screen is a View, a ViewModel, and an SDK call:

```tsx
// With the skill: the View renders one state and forwards one event.
import type { ReactElement } from "react";
import { useLeads } from "../viewmodels/useLeads";

export function LeadList(): ReactElement {
  const { state, refresh } = useLeads();
  switch (state.status) {
    case "loading":
      return <p>Loading…</p>;
    case "empty":
      return <p>No leads yet. <button type="button" onClick={refresh}>Refresh</button></p>;
    case "forbidden":
      return <p>You do not have permission to view leads.</p>;
    case "error":
      return <p>Something went wrong. <button type="button" onClick={refresh}>Retry</button></p>;
    case "ready":
      return (
        <ul>
          {state.rows.map((lead) => (
            <li key={lead.id}>
              <a href={`/leads/${lead.id}`}>{lead.name}</a>
            </li>
          ))}
        </ul>
      );
  }
}
```

The ViewModel owns the SDK call, the status union, and the retry; the View
owns only rendering and events. The lint config rejects the first version's
`fetch` in a view, the raw URL, and the clickable `div`.

## The architecture contract

```text
View (JSX)  ──►  ViewModel (hook)  ──►  SDK (plain TS)  ──►  Backend API
     ▲                 │                    │
     └── state/events ─┘                    └── ports: TokenStore, Transport, Clock
                       └── ports: Navigator, Notifier, Permissions
```

| Layer | Owns | Must not import |
|---|---|---|
| **View** | JSX, layout, styling, a11y, event forwarding | the SDK, `fetch`, tokens, business rules |
| **ViewModel** | Presentation state, commands, derived values, SDK orchestration | `react-dom`, `react-native`, `chrome.*`, router internals |
| **SDK** | Typed HTTP client, DTOs, error normalization, auth/tenant headers | React, any UI, any platform global |

The full contract, including feature folders, the error envelope, and the
testing pyramid, is in
[`skills/react-best-practices/references/frontend-architecture.md`](skills/react-best-practices/references/frontend-architecture.md).

## The lints config

[`lints/eslint.config.mjs`](lints/eslint.config.mjs) is a copy-in ESLint 9
flat config. It pins:

- **Layer walls:** `no-restricted-imports` overrides for views, viewmodels
  and the SDK.
- **Hooks:** `react-hooks/rules-of-hooks` and `react-hooks/exhaustive-deps`.
- **Accessibility:** `jsx-a11y/alt-text`, `jsx-a11y/anchor-is-valid`.
- **Type discipline:** `ban-ts-comment` (a reason is required on
  `@ts-expect-error`; `ts-ignore` and `ts-nocheck` are errors),
  `consistent-type-imports`, `explicit-module-boundary-types`,
  `no-unnecessary-type-assertion`, `switch-exhaustiveness-check`.
- **Async discipline:** `no-floating-promises`, `no-misused-promises`.
- **Silencing:** `@eslint-community/eslint-comments` requires a description
  and rejects an unlimited disable.
- **One logger:** `no-console` is an error.

[`lints/check/`](lints/README.md) is the violation harness: one deliberate file
per rule with a `// expect:<rule>` marker, plus a clean control.
[`scripts/check-lints.sh`](scripts/check-lints.sh) fails if a marked rule
stays quiet, if anything unmarked fires, or if `tsc --noEmit` fails on the
same files. Every rule in the config is proven, not assumed.

## Architecture diagrams

The repository ships eight Archify diagrams under `docs/architecture/`. Each diagram is a
standalone HTML page you can open, zoom and read in a browser, and each is exported next to
it as a self-contained `.svg` for dropping into issues, docs and PRs. The index, with the
source JSON and every HTML and SVG, is in
[`docs/architecture/README.md`](docs/architecture/README.md).

<p align="center"><img src="docs/architecture/c4-containers.svg" alt="C4 container diagram of beautiful-react: the agent runtime delivers three agent skills, an ESLint 9 flat config and CI gates, which shape a React app of Views and ViewModels over a shared SDK that reaches browser storage and the Backend API through injected ports, with lint walls between the layers." width="92%"></p>

| Diagram | What it shows | SVG |
|---|---|---|
| [c4-containers](docs/architecture/c4-containers.html) | The delivery mechanism and the application it produces | [svg](docs/architecture/c4-containers.svg) |
| [services-slices](docs/architecture/services-slices.architecture.html) | The module topology and the lint walls between the layers | [svg](docs/architecture/services-slices.architecture.svg) |
| [auth-algorithm](docs/architecture/auth-algorithm.workflow.html) | The credential algorithm, from the mounted View to the authorized request | [svg](docs/architecture/auth-algorithm.workflow.svg) |
| [outbox-algorithm](docs/architecture/outbox-algorithm.workflow.html) | The async path: the query cache, its retries and the optimistic rollback | [svg](docs/architecture/outbox-algorithm.workflow.svg) |
| [auth-sequence](docs/architecture/auth-sequence.sequence.html) | One request end to end, and the single screen state it produces | [svg](docs/architecture/auth-sequence.sequence.svg) |
| [outbox-sequence](docs/architecture/outbox-sequence.sequence.html) | The async path in time, from a cache miss to a retried mutation | [svg](docs/architecture/outbox-sequence.sequence.svg) |
| [database-dataflow](docs/architecture/database-dataflow.dataflow.html) | Where the data goes: browser storage, the client cache and the Backend API | [svg](docs/architecture/database-dataflow.dataflow.svg) |
| [runtime-lifecycle](docs/architecture/runtime-lifecycle.lifecycle.html) | The runtime states of a screen, and the endings | [svg](docs/architecture/runtime-lifecycle.lifecycle.svg) |

The diagrams are conceptual and source-backed: every component and edge traces to this
README, to the frontend architecture reference and to the lint config. Two roles are
adapted for a browser client: there is no client-side outbox and no client-side database,
so the async path is the query cache and the data path is browser storage plus HTTP.

## Landing assets

`scripts/landing/` is a hand-run pipeline that produces the art a landing
needs from `landings.toml`: full-bleed backgrounds, card key-art, transparent
icons, SVG diagrams, AVIF sidecars, Open Graph cards and the favicon ladder.
The brand lives in one `[brand]` block, every output carries a `-vN` version,
and the app consumes a generated `manifest.json` instead of path strings.

```bash
python3 scripts/landing/landings-gen.py --dry-run   # plan, no API calls
python3 scripts/landing/landings-gen.py             # generate what is missing
python3 scripts/landing/landings-avif.py            # AVIF + manifest
python3 scripts/landing/test_landings.py            # offline logic checks
```

It is a copy-in tool with its own dependencies (Pillow, optional vtracer) and
an image-model key; the skills never invoke it automatically. Copy-in,
configuration and the output contract are in
[`scripts/landing/README.md`](scripts/landing/README.md).

## Deploy

The app this pack produces is deployed by
[beautiful-devops-frontend](https://github.com/Facta-Dev/beautiful-devops-frontend):
build once (`npm ci && npm run build` -> `dist/` with hashed assets), then that
pack seals the tree, renders `config.json` per environment, applies the cache
and security headers, probes and rolls back. Never rebuild per environment; the
handoff is defined in `PLAYBOOK_DEVOPS_FRONTEND.md` section 3.3.

## What it does not do

- The skills contain instructions and reference text only. They make no
  network calls and collect no data ([PRIVACY.md](PRIVACY.md)).
- When a Node.js toolchain is available, the skills run `tsc`, `eslint`, and
  `vitest` on your project; without one, they work from the code alone.
- The lint config is a copy-in unit, not a dependency. It does not install
  itself, and it does not weaken an existing config you merge it into.
- The landing pipeline is a hand-run tool, not an agent action: it needs an
  image-model key and is deliberately outside every build and CI gate.

## Repository layout

```text
docs/
  architecture/          eight Archify diagrams (C4, slices, auth,
                         outbox, dataflow, lifecycle)
skills/
  react-best-practices/   SKILL.md + references/ (React 19, patterns,
                          architecture, strict TypeScript)
  react-review/           SKILL.md (report format, ranking, waived gates)
  react-port/             SKILL.md (Vue/Svelte/Angular/jQuery/class → React)
  landing-assets/         SKILL.md (brand art: backgrounds, cards, icons, OG)
lints/
  eslint.config.mjs       the drop-in
  check/                  the violation harness + byte-identical config
scripts/
  check-skill.py          frontmatter, links, evals, manifests
  landing/                hand-run brand-art pipeline (Python) + landings.toml
  check-lints.sh          every pinned rule fires
  check-examples.py       TypeScript blocks compile
  examples.json           the ledger of deliberately skipped blocks
  package-openai-plugin.py
tests/                    unit, contracts, integration, e2e
examples/
  review-inventory.md     a full worked review
tests/                    unit, contracts, integration and CI-gate suites
```

## Sources

The skills distill, and cite where they disagree:

- The React 19 documentation (components, hooks, Actions, Suspense, Server
  Components).
- The React patterns the community converged on (composition, controlled
  components, custom hooks, state machines, optimistic updates).
- The TypeScript strict handbook (discriminated unions, branded ids,
  exhaustive switches).
- The facta frontend handbook (`PLAYBOOK_FRONTEND.md`): View → ViewModel →
  SDK, feature folders, the error envelope, the testing pyramid.

## Contributing

Rule proposals are welcome; open an issue with the
[rule template](.github/ISSUE_TEMPLATE/propose-a-rule.yml) and a source. A
rule without a source and a failing example is a preference, not a rule.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## Siblings

Beautiful React is part of the Beautiful series for the facta playbooks, the
21 implementations of [ai-coding-playbook](https://github.com/Facta-Dev/ai-coding-playbook):
[beautiful-android](https://github.com/Facta-Dev/beautiful-android),
[beautiful-cli](https://github.com/Facta-Dev/beautiful-cli),
[beautiful-cli-rust](https://github.com/Facta-Dev/beautiful-cli-rust),
[beautiful-desktop-gpui](https://github.com/Facta-Dev/beautiful-desktop-gpui),
[beautiful-devops](https://github.com/Facta-Dev/beautiful-devops),
[beautiful-devops-cli](https://github.com/Facta-Dev/beautiful-devops-cli),
[beautiful-devops-extension](https://github.com/Facta-Dev/beautiful-devops-extension),
[beautiful-devops-frontend](https://github.com/Facta-Dev/beautiful-devops-frontend),
[beautiful-devops-mobile](https://github.com/Facta-Dev/beautiful-devops-mobile),
[beautiful-electron](https://github.com/Facta-Dev/beautiful-electron),
[beautiful-extension](https://github.com/Facta-Dev/beautiful-extension),
[beautiful-go](https://github.com/Facta-Dev/beautiful-go),
[beautiful-ios](https://github.com/Facta-Dev/beautiful-ios),
[beautiful-j2ee](https://github.com/Facta-Dev/beautiful-j2ee),
[beautiful-mcp](https://github.com/Facta-Dev/beautiful-mcp),
[beautiful-nodejs](https://github.com/Facta-Dev/beautiful-nodejs),
[beautiful-python](https://github.com/Facta-Dev/beautiful-python),
[beautiful-qt](https://github.com/Facta-Dev/beautiful-qt),
[beautiful-react-native](https://github.com/Facta-Dev/beautiful-react-native),
[beautiful-rust](https://github.com/Facta-Dev/beautiful-rust).

The playbook is the normative 1 in the 1:n series; this repository is one of the
21 implementations, and every sibling ships the same three-skill shape.

## License

MIT — see [LICENSE](LICENSE).
