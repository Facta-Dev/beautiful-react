# Landing assets from a brand-driven manifest

Generated landing art (hero backgrounds, card key-art, icons, OG share images)
comes from a manifest, not from hand-picked URLs in a component. The manifest
carries `-vN` versioning in each asset name, so the filesystem is the cache:
regenerate by bumping the version or deleting the file. Emit AVIF with a WebP
fallback, and mark decorative art `alt=""` (PLAYBOOK_FRONTEND §2, §6.1).

```tsx
// landing-manifest.ts
export const landingManifest = {
  hero: { image: "landing-v1" },
  sections: [
    { id: "metrics", tone: "aqua", image: "landing-metrics-v1" },
  ],
  cards: [
    { page: "landing", name: "ingest-v1" },
    { page: "landing", name: "classify-v1" },
  ],
};

// Hero.tsx — generated hero art under a baked gradient scrim.
export function Hero({ name }: { name: string }) {
  return (
    <section className="relative overflow-hidden">
      <Backdrop name={name} eager />
      <div className="hero-scrim" aria-hidden="true" />
      <div className="relative z-10 mx-auto max-w-7xl px-6 pt-36 pb-24">
        <h1 className="text-4xl font-bold">The headline sits above the scrim</h1>
      </div>
    </section>
  );
}
```

```css
/* Baked scrim: keeps copy contrast over any generated art, melts into the
   page's slate base at the bottom edge. */
.hero-scrim {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(60% 90% at 65% 0%, rgba(45, 212, 191, 0.10), transparent 70%),
    linear-gradient(rgba(15, 23, 42, 0.58), var(--color-bg));
}

/* Card key-art: dissolves into the card's bottom edge and lifts on hover. */
.card-dissolve {
  background: linear-gradient(to top, var(--color-surface-2), transparent 32%);
}
.card-art {
  transition: transform var(--motion-fast) var(--ease-emphasized);
}
.card:hover .card-art {
  transform: translateY(-4px);
}
```

```tsx
// Backdrop.tsx — full-bleed background under the scrim.
export function Backdrop({ name, eager = false }: { name: string; eager?: boolean }) {
  return (
    <picture className="absolute inset-0 -z-10" aria-hidden="true">
      <source type="image/avif" srcSet={`/assets/web/${name}/bg.avif`} />
      <img
        src={`/assets/web/${name}/bg.webp`}
        alt=""
        loading={eager ? "eager" : "lazy"}
        fetchPriority={eager ? "high" : undefined}
        className="h-full w-full object-cover"
      />
    </picture>
  );
}

// CardImage.tsx — top-of-card key-art with the bottom-edge dissolve.
export function CardImage({ page, name }: { page: string; name: string }) {
  return (
    <div className="relative overflow-hidden">
      <img
        src={`/assets/images/${page}/im-${name}.webp`}
        alt=""
        loading="lazy"
        decoding="async"
        className="card-art aspect-[3/2] w-full object-cover"
      />
      <div className="card-dissolve absolute inset-0" aria-hidden="true" />
    </div>
  );
}
```

```tsx
// ModalHero.tsx — the product sheet's full-bleed 10:4 banner. Native 1200x480
// art (im-modal-<key>-v1), never the 3:2 card art CSS-cropped to 10:4.
export function ModalHero({ page, key }: { page: string; key: string }) {
  return (
    <img
      src={`/assets/images/${page}/im-modal-${key}-v1.webp`}
      alt=""
      width={1200}
      height={480}
      className="aspect-[10/4] w-full object-cover"
    />
  );
}
```
