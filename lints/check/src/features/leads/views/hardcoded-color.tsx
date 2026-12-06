// Colors come from the brand/tokens layer, never as literals; layout reads come
// from a ref (getBoundingClientRect / ResizeObserver), never the computed style.
declare const rgb: (...args: number[]) => string;
declare const hsl: (...args: number[]) => string;

// expect:no-restricted-syntax
export const hexString = "#0f172a";
// expect:no-restricted-syntax
export const rgbCall = rgb(15, 23, 42);
// expect:no-restricted-syntax
export const hslCall = hsl(220, 47, 18);
// expect:no-restricted-syntax
export const svgFill = <rect fill="#0f172a" />;
// expect:no-restricted-syntax
export const computed = getComputedStyle(document.documentElement);
// expect:no-restricted-syntax
export const computedWindow = window.getComputedStyle(document.documentElement);
