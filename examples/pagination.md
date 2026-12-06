# Pagination: windowed chips, URL sync, no flash

The ideal: page, pageSize, sortBy and sortDir live in URL `searchParams` so a
list is shareable and survives reload/back. Until the API supports offset
pagination, page an in-memory array with `usePaged` (the `deino`
`pager.tsx` / `use-paged.ts` client-state default); the page auto-clamps when
the list shrinks. Keep the previous page's rows while fetching
(`keepPreviousData`) so the list does not flash to empty.

```tsx
import { useEffect, useMemo, useState } from "react";

const WINDOW = 5;

function windowPages(page: number, pageCount: number): number[] {
  if (pageCount <= WINDOW) return Array.from({ length: pageCount }, (_, i) => i + 1);
  const half = Math.floor(WINDOW / 2);
  let start = Math.max(1, page - half);
  const end = Math.min(pageCount, start + WINDOW - 1);
  start = Math.max(1, end - WINDOW + 1);
  return Array.from({ length: end - start + 1 }, (_, i) => start + i);
}

export function Pager({ page, pageCount, isFetching, onPage }: {
  page: number;          // 1-based
  pageCount: number;     // total pages (>= 1)
  isFetching: boolean;   // disable controls while fetching
  onPage: (page: number) => void;
}) {
  if (pageCount <= 1) return null;
  const go = (next: number) => onPage(Math.min(Math.max(1, next), pageCount));
  const pages = windowPages(page, pageCount);

  return (
    <nav aria-label="Pagination" className="flex items-center gap-1.5">
      <button type="button" onClick={() => go(page - 1)} disabled={page <= 1 || isFetching} aria-label="Previous page">
        Prev
      </button>

      {pages[0] !== 1 ? <span aria-hidden="true">…</span> : null}
      {pages.map((p) => (
        <button
          key={p}
          type="button"
          onClick={() => go(p)}
          disabled={isFetching}
          aria-current={p === page ? "page" : undefined}
          aria-label={`Page ${p}`}
        >
          {p}
        </button>
      ))}
      {pages[pages.length - 1] !== pageCount ? <span aria-hidden="true">…</span> : null}

      <button type="button" onClick={() => go(page + 1)} disabled={page >= pageCount || isFetching} aria-label="Next page">
        Next
      </button>
      <span>{page} / {pageCount}</span>
    </nav>
  );
}

// Client-state default while the API lacks offset pagination.
export function usePaged<T>(items: readonly T[], pageSize = 10) {
  const [page, setPage] = useState(1);
  const pageCount = Math.max(1, Math.ceil(items.length / pageSize));
  const safePage = Math.min(Math.max(1, page), pageCount);
  useEffect(() => { if (page > pageCount) setPage(pageCount); }, [page, pageCount]);
  const pageItems = useMemo(
    () => items.slice((safePage - 1) * pageSize, safePage * pageSize),
    [items, safePage, pageSize],
  );
  return { page: safePage, setPage, pageItems, pageCount };
}
```
