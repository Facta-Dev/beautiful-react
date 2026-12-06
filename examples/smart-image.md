# SmartImage: no CLS, clean fallback

Reserve the aspect ratio or dimensions before the image loads, negotiate AVIF
over WebP, and fall back to the brand surface color when the asset fails.
Decorative art is `alt=""`; meaningful images get a descriptive `alt`
(PLAYBOOK_FRONTEND §6.1).

```tsx
import { useState } from "react";

export function SmartImage({ src, avifSrc, alt, aspect = "3 / 2", eager = false }: {
  src: string;
  avifSrc?: string;
  alt: string;
  aspect?: string;
  eager?: boolean;
}) {
  const [failed, setFailed] = useState(false);

  if (failed) {
    return <div role="img" aria-label={alt} style={{ aspectRatio: aspect, background: "var(--color-surface-subtle)" }} />;
  }

  return (
    <picture style={{ aspectRatio: aspect }} className="block w-full overflow-hidden">
      {avifSrc ? <source type="image/avif" srcSet={avifSrc} /> : null}
      <img
        src={src}
        alt={alt}
        loading={eager ? "eager" : "lazy"}
        decoding="async"
        fetchPriority={eager ? "high" : undefined}
        onError={() => setFailed(true)}
        className="h-full w-full object-cover"
      />
    </picture>
  );
}
```
