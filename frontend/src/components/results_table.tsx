import type { AskResponse } from "../types";

interface Props {
  result: AskResponse;
}

export default function ResultsTable({ result }: Props) {
  return (
    <div className="results">
      <div className="result-heading">
        <h3>Query results</h3>
        <span>{result.row_count} rows returned</span>
      </div>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              {result.columns.map((column) => (
                <th key={column}>{column}</th>
              ))}
            </tr>
          </thead>

          <tbody>
            {result.rows.map((row, index) => (
              <tr key={index}>
                {result.columns.map((column) => (
                  <td key={column}>
                    {String(row[column] ?? "")}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <button
        className="secondary-button"
        onClick={() => {
          const csv = [
            result.columns.join(","),
            ...result.rows.map((row) =>
              result.columns
                .map((column) =>
                  JSON.stringify(row[column] ?? "")
                )
                .join(",")
            ),
          ].join("\n");

          const blob = new Blob([csv], {
            type: "text/csv;charset=utf-8;",
          });

          const url = URL.createObjectURL(blob);
          const link = document.createElement("a");
          link.href = url;
          link.download = "query-results.csv";
          link.click();
          URL.revokeObjectURL(url);
        }}
      >
        Export CSV
      </button>
    </div>
  );
}