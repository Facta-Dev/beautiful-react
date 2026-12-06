# Product sheet (bottom-sheet modal)

The product sheet is a bottom-sheet modal (`max-width: 40rem`) built on Motion
+ the existing focus-trap primitive — never a sheet library. A full-bleed native
10:4 banner (1200x480) sits OUTSIDE the padded content. Copy renders
hook -> value -> proof with a `description` fallback. Close always; View more
when `href` is set (`target="_blank" rel="noopener noreferrer"`); Buy only when
`contact` is passed.

```tsx
import { useRef } from "react";
import { AnimatePresence, motion } from "motion/react";
import { useDialogFocus } from "./use-dialog-focus";

const contactHref = (contact: string, title = "") =>
  contact.includes("@")
    ? `mailto:${contact}?subject=${encodeURIComponent(title)}`
    : `https://wa.me/${contact}?text=${encodeURIComponent(title)}`;

export function ProductSheet({ open, onClose, image, title, hook, value, proof, description, href, contact }: {
  open: boolean;
  onClose: () => void;
  image?: string;
  title?: string;
  hook?: string;
  value?: string;
  proof?: string;
  description?: string;
  href?: string;
  contact?: string; // email or wa.me digits; omit to hide Buy
}) {
  const panelRef = useRef<HTMLDivElement | null>(null);
  useDialogFocus(panelRef, open, onClose);

  return (
    <AnimatePresence>
      {open && (
        <motion.div
          role="dialog" aria-modal="true" aria-labelledby="sheet-title"
          initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex items-end justify-center bg-black/60 sm:items-center"
          onClick={onClose}
        >
          <motion.div
            ref={panelRef}
            initial={{ y: 24, opacity: 0 }} animate={{ y: 0, opacity: 1 }} exit={{ y: 24, opacity: 0 }}
            className="w-full max-w-[40rem] rounded-t-2xl bg-[var(--color-surface)]"
            onClick={(e) => e.stopPropagation()}
          >
            {image && (
              <div className="relative w-full aspect-[10/4] overflow-hidden bg-[var(--color-surface-subtle)]">
                <img src={image} alt={title || ""} width={1200} height={480} className="h-full w-full object-cover" />
              </div>
            )}
            <div className="px-6 py-5">
              {title && <h3 id="sheet-title" className="font-serif text-2xl">{title}</h3>}
              {hook && <p className="font-medium">{hook}</p>}
              {value && <p className="mt-2 text-[var(--color-text-secondary)]">{value}</p>}
              {proof && <p className="mt-3 text-[var(--color-brand-primary)]">{proof}</p>}
              {!hook && !value && description && <p className="text-[var(--color-text-secondary)]">{description}</p>}
              <div className="mt-4 flex gap-3">
                <button type="button" onClick={onClose}>Close</button>
                {href && <a href={href} target="_blank" rel="noopener noreferrer">View more</a>}
                {contact && <a href={contactHref(contact, title)} target="_blank" rel="noopener noreferrer">Buy</a>}
              </div>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
```

```tsx
// Card-grid wiring + the modals schema. The modals key equals the manifest card
// key (landings.toml [pages.landing.cards]): ingest-v1 -> "ingest", classify-v1
// -> "classify". The card uses 3:2 art; the sheet uses the dedicated 10:4
// im-modal-<key>-v1 hero.
const modals = {
  ingest: { hook: "…", value: "…", proof: "…", href: "https://example.com/ingest" },
  classify: { hook: "…", value: "…", proof: "…", href: "https://example.com/classify" },
};

export function CardGrid({ cards, onOpen }: {
  cards: { key: string; image: string; modalImage: string; title: string }[];
  onOpen: (copy: { hook?: string; value?: string; proof?: string; href?: string }) => void;
}) {
  return (
    <div className="grid gap-4 sm:grid-cols-2">
      {cards.map((c) => (
        <button key={c.key} type="button" onClick={() => onOpen(modals[c.key] ?? {})}>
          <img src={c.image} alt={c.title} className="aspect-[3/2] w-full object-cover" />
          <span>{c.title}</span>
        </button>
      ))}
    </div>
  );
}
```
