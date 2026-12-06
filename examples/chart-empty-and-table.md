# Chart empty state and sr-only data table

Every chart has two companions: `ChartEmpty` for the no-data state, and an
`sr-only` `ChartDataTable` so assistive tech reaches the numbers even though
the SVG is `role="img"` + labelled. The empty state is a quiet centered
caption, not an error (see the empty/error/skeleton trichotomy in
react-best-practices §15).

```tsx
export function ChartEmpty({ message = "No data" }: { message?: string }) {
  return (
    <div role="img" aria-label={message} className="flex min-h-24 w-full items-center justify-center font-mono uppercase tracking-widest">
      {message}
    </div>
  );
}

export function ChartDataTable({ caption, columns, rows }: {
  caption: string;
  columns: readonly { header: string }[];
  rows: readonly (readonly React.ReactNode[])[];
}) {
  return (
    <table className="sr-only">
      <caption>{caption}</caption>
      <thead>
        <tr>{columns.map((c, i) => <th key={i} scope="col">{c.header}</th>)}</tr>
      </thead>
      <tbody>
        {rows.map((row, ri) => (
          <tr key={ri}>
            {row.map((cell, ci) => ci === 0 ? <th key={ci} scope="row">{cell}</th> : <td key={ci}>{cell}</td>)}
          </tr>
        ))}
      </tbody>
    </table>
  );
}
```
