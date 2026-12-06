# Theme tokens in :root

Radius, motion, elevation, focus ring, typography and status colors are declared
once in `:root`; components reference the variables, never literal values. The
focus ring keeps WCAG 2.2 SC 2.4.11 (Focus Appearance): the halo must read
>= 3:1 against the unfocused state.

```css
:root {
  /* radius by scope */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;

  /* motion */
  --motion-fast: 140ms;
  --motion-base: 220ms;
  --ease-emphasized: cubic-bezier(0.2, 0, 0, 1);

  /* elevation */
  --elev-card: 0 1px 2px rgba(0, 0, 0, 0.18);
  --elev-raised: 0 20px 40px rgba(0, 0, 0, 0.45);

  /* focus ring — WCAG 2.4.11: >= 3:1 vs unfocused */
  --focus-ring: 0 0 0 4px rgba(192, 132, 252, 0.45);

  /* typography */
  --font-display: "Fraunces", serif;
  --font-body: "IBM Plex Sans", sans-serif;
  --font-mono: "JetBrains Mono", monospace;

  /* status (success / warn / critical / idle) */
  --color-status-ok: #10b981;
  --color-status-warn: #f59e0b;
  --color-status-critical: #fb5a8a;
  --color-status-idle: #8a78b8;
}
```

```tsx
// Components consume the variables, never literal values.
export function ActionButton({ children }: { children: React.ReactNode }) {
  return (
    <button
      type="button"
      className="rounded-[var(--radius-sm)] font-body transition-[transform] duration-[var(--motion-fast)] focus-visible:shadow-[var(--focus-ring)]"
    >
      {children}
    </button>
  );
}
```
