// Charts are declarative: React renders the SVG; d3 is for the math only.
// expect:no-restricted-imports
import { select } from "d3-selection";
export const selectFn = select;
