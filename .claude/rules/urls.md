---
paths:
  - "skills/react-best-practices/**"
  - "examples/pagination.md"
---

# URL and route rules

Binding (read before editing here):
[`PLAYBOOK_URLS.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_URLS.md)
and `skills/react-best-practices/SKILL.md` section 5.

- The frontend route shape mirrors the URL playbook:
  `/{userType}/{module}/{resource}[/{resourceId}]`. The `{userType}` segment is
  an experience namespace, never an authorization claim.
- Routes are built in exactly one place (a `routes` builder object), never
  hand-written as strings in a component or a ViewModel.
- URL is state: filters, tabs, pagination and selected ids belong in the URL
  when the screen should survive a refresh or a shared link. Read via the
  router's typed params, not `window.location`
  (`skills/react-best-practices` section 5, `examples/pagination.md`).
- A new route adds its builder and its View wiring together; a route shape
  change updates the builder, its test and every caller in one change.
