interface Props {
  onSelect: (question: string) => void;
}

const examples = [
  "Show all customers from Maharashtra",
  "Which products generated the highest revenue?",
  "Show total revenue by month",
  "How many orders does each customer have?",
  "Show the top 5 customers by spending",
];

export default function Sidebar({ onSelect }: Props) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">AI</div>
        <div>
          <h2>Data Analyst</h2>
          <span>Natural language SQL</span>
        </div>
      </div>

      <div className="sidebar-section">
        <p className="section-label">EXAMPLE QUESTIONS</p>

        {examples.map((example) => (
          <button
            className="example-button"
            key={example}
            onClick={() => onSelect(example)}
          >
            {example}
          </button>
        ))}
      </div>

      <div className="database-status">
        <span className="status-dot" />
        SQLite database connected
      </div>
    </aside>
  );
}