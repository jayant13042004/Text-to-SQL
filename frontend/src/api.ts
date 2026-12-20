import type { AskResponse } from "./types";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function askQuestion(
  question: string,
  previousContext: string
): Promise<AskResponse> {
  const response = await fetch(`${API_URL}/api/ask`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      previous_context: previousContext,
    }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Something went wrong.");
  }

  return data;
}