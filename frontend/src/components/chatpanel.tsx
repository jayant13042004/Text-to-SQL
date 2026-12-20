interface Props {
  question: string;
  setQuestion: (value: string) => void;
  onSubmit: () => void;
  loading: boolean;
}

export default function ChatPanel({
  question,
  setQuestion,
  onSubmit,
  loading,
}: Props) {
  return (
    <div className="chat-panel">
      <textarea
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        placeholder="Ask a question about your database..."
        rows={3}
        onKeyDown={(event) => {
          if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            onSubmit();
          }
        }}
      />

      <button
        className="primary-button"
        onClick={onSubmit}
        disabled={loading || question.trim().length < 3}
      >
        {loading ? "Analysing..." : "Generate SQL"}
      </button>
    </div>
  );
}