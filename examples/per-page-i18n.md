# Per-page i18n

Each page of `landings`, `auth`, `user` and `admin` ships its own
`{page}_{lang}.json`. The loader resolves `{domain,module,page}` for the active
language, falls back to the default when a key or file is missing, and caches
the resolved dictionary. ViewModels emit keys; Views resolve text
(PLAYBOOK_FRONTEND §5).

```json
// user/modules/funnels/locales/leads-list_en.json
{
  "pageTitle": "Leads",
  "empty": "No leads yet.",
  "noMatch": "No leads match the filters.",
  "showing": "Showing {{from}}-{{to}} of {{total}}"
}
```

```tsx
// page-loader.ts + usePageTranslation.ts (framework-free loader, React hook)
import { useEffect, useState } from "react";

const cache = new Map<string, Record<string, string>>();

export async function loadPageDict(domain: string, module: string, page: string, lang: string, fallbackLang: string) {
  const key = `${domain}:${module}:${page}:${lang}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const [preferred, fallback] = await Promise.all([
    import(`./locales/${page}_${lang}.json`).catch(() => null),
    import(`./locales/${page}_${fallbackLang}.json`).catch(() => null),
  ]);
  const dict = { ...(fallback?.default ?? {}), ...(preferred?.default ?? {}) };
  cache.set(key, dict);
  return dict;
}

export function usePageTranslation(domain: string, module: string, page: string) {
  const [dict, setDict] = useState<Record<string, string>>({});
  useEffect(() => {
    let alive = true;
    void loadPageDict(domain, module, page, "en", "en").then((d) => { if (alive) setDict(d); });
    return () => { alive = false; };
  }, [domain, module, page]);
  return (key: string): string => dict[key] ?? key;
}
```
