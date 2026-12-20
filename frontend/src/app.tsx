import { useState } from "react";
import Sidebar from "./components/sidebar";
import ChatPanel from "./components/chatpanel";
import ResultsTable from "./components/results_table";
import { askQuestion } from "./api";
import type { AskResponse } from "./types";
import "./style.css";

export default function App() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState<AskResponse | null>(null);
  const [previousContext, setPreviousContext] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit() {
    if (!question.trim() || loading) return;

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await askQuestion(question, previousContext);

      setResult(response);
      setPreviousContext(
        `${previousContext}\nQuestion: ${question}\nSQL: ${response.sql}`
      );
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app-layout">
      <Sidebar
        onSelect={(value) => {
          setQuestion(value);
        }}
      />

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>AI Database Analyst</h1>
            <p>Ask questions. Get answers from your data.</p>
          </div>

          <span className="model-tag">Gemini powered</span>
        </header>

        <section className="welcome">
          <div className="welcome-icon">✦</div>
          <h2>What would you like to know?</h2>
          <p>
            Ask questions in plain English. I'll generate SQL
            and retrieve the relevant information.
          </p>
        </section>

        <ChatPanel
          question={question}
          setQuestion={setQuestion}
          onSubmit={handleSubmit}
          loading={loading}
        />

        {error && <div className="error-message">{error}</div>}

        {loading && (
          <div className="loading-message">
            Generating and validating your SQL query...
          </div>
        )}

        {result && (
          <section className="answer-section">
            <div className="answer-heading">
              <h2>Generated SQL</h2>
              <span>
                {result.execution_time_ms.toFixed(0)} ms
              </span>
            </div>

            <pre className="sql-block">
              <code>{result.sql}</code>
            </pre>

            <p className="explanation">{result.explanation}</p>

            {result.corrected && (
              <p className="correction-note">
                The initial query failed. An automatic correction
                was attempted.
              </p>
            )}

            <ResultsTable result={result} />
          </section>
        )}

        <footer>
          AI Database Analyst · Built with FastAPI and Gemini
        </footer>
      </main>
    </div>
  );
}