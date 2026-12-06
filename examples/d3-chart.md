# Declarative d3 chart

React renders the SVG; d3 is used for the MATH only — scales, shape generators
and ticks (`deino` `chart-primitives.ts:5-8`, `bar-chart.tsx:124-218`). No
`d3-selection` / `d3-axis` / `d3-transition`: imperative SVG mutation is a
review finding. Theme-bound CSS variables feed `fill`/`stroke` (no raw hex),
and the chart ships a `ChartTooltip`, a `ChartEmpty` state, and an `sr-only`
`ChartDataTable` (see `chart-empty-and-table.md`).

```tsx
import { useId, useMemo, useState } from "react";
import { scaleBand, scaleLinear } from "d3"; // math only, tree-shaken

// Theme-bound, no raw hex: SVG fill/stroke read semantic CSS variables.
const TONE = "var(--color-signal)";
const GRID = "var(--color-border)";
const AXIS = "var(--color-border-strong)";
const TEXT = "var(--color-foreground-subtle)";

function formatValue(value: number): string {
  if (!Number.isFinite(value)) return "—";
  const abs = Math.abs(value);
  if (abs >= 1_000_000) return `${value / 1_000_000}M`;
  if (abs >= 1_000) return `${value / 1_000}k`;
  return value.toFixed(2).replace(/\.00$/, "");
}

export function BarChart({ data }: { data: { label: string; value: number }[] }) {
  const titleId = useId();
  const [active, setActive] = useState<number | null>(null);
  const width = 640, height = 240;
  const m = { top: 12, right: 16, bottom: 28, left: 40 };
  const innerW = width - m.left - m.right;
  const innerH = height - m.top - m.bottom;

  const rows = useMemo(() => data.filter((d) => Number.isFinite(d.value)), [data]);
  if (rows.length === 0) return <ChartEmpty message="No data" />;

  const x = scaleBand().domain(rows.map((d) => d.label)).range([0, innerW]).padding(0.3);
  const y = scaleLinear().domain([0, Math.max(...rows.map((d) => d.value))]).nice().range([innerH, 0]);
  const activeRow = active !== null ? rows[active] : undefined;

  return (
    <div className="relative">
      <svg role="img" aria-labelledby={titleId} width={width} height={height} onPointerLeave={() => setActive(null)}>
        <title id={titleId}>Distribution bar chart</title>
        <g transform={`translate(${m.left},${m.top})`}>
          {y.ticks(4).map((t) => (
            <g key={t} transform={`translate(0,${y(t)})`}>
              <line x1={0} x2={innerW} stroke={GRID} />
              <text x={-8} dy="0.32em" textAnchor="end" fill={TEXT} fontSize={10}>{formatValue(t)}</text>
            </g>
          ))}
          <line x1={0} x2={innerW} y1={innerH} y2={innerH} stroke={AXIS} />
          {rows.map((d, i) => (
            <rect
              key={d.label}
              x={x(d.label) ?? 0}
              y={y(d.value)}
              width={x.bandwidth()}
              height={innerH - y(d.value)}
              fill={TONE}
              opacity={active === i ? 1 : 0.78}
              onPointerEnter={() => setActive(i)}
            />
          ))}
        </g>
      </svg>

      {activeRow && (
        <ChartTooltip
          x={m.left + (x(activeRow.label) ?? 0) + x.bandwidth() / 2}
          y={m.top + y(activeRow.value)}
        >
          {activeRow.label} {formatValue(activeRow.value)}
        </ChartTooltip>
      )}

      <ChartDataTable
        caption="Distribution bar chart"
        columns={[{ header: "Category" }, { header: "Value" }]}
        rows={rows.map((d) => [d.label, formatValue(d.value)])}
      />
    </div>
  );
}
```
