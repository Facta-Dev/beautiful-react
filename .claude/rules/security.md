---
paths:
  - "skills/**"
  - "examples/**"
  - "lints/**"
---

# Security rules

Binding (read before editing here):
[`PLAYBOOK_SECURITY.md`](https://github.com/Facta-Dev/ai-coding-playbook/blob/main/PLAYBOOK_SECURITY.md)
and `skills/react-best-practices/SKILL.md` section 11.

- A client SPA has no client-side authorization. Do not invent a client-side
  permission check as a security boundary; a hidden button is UX, the API must
  still reject the request.
- No secret, token or credential in source, scripts, docs, prompts, generated
  assets, logs or a test fixture.
- React escapes text by default. `dangerouslySetInnerHTML` is a reviewed
  exception with a sanitizer and a comment naming the trust boundary. No
  `eval`/`new Function` anywhere.
- Validate URLs before rendering them: allowlist schemes (`https:`, `mailto:`,
  relative) at the boundary; a `javascript:` or `data:` URL in an `href`/`src`
  is script execution.
- CSP is the second lock: no `unsafe-inline`/`unsafe-eval` in production.
- Never weaken a check, lint rule or deploy guard to make a change pass.
