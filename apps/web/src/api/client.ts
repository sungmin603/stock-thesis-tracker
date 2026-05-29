import type {
  LLMOutputRead,
  StockRead,
  ThesisCreate,
  ThesisDefaultsResponse,
  ThesisDraftResponse,
  ThesisRead,
  ThesisReviewCreate,
  ThesisReviewRead,
} from "@stock-thesis-tracker/shared-types";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || `Request failed with status ${response.status}`);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return response.json() as Promise<T>;
}

export const api = {
  getStock: (ticker: string) => request<StockRead>(`/api/stocks/${encodeURIComponent(ticker)}`),
  listTheses: () => request<ThesisRead[]>("/api/theses"),
  createThesis: (payload: ThesisCreate) =>
    request<ThesisRead>("/api/theses", { method: "POST", body: JSON.stringify(payload) }),
  getThesisDefaults: () => request<ThesisDefaultsResponse>("/api/ai/thesis-defaults"),
  listLLMOutputs: (limit = 50) => request<LLMOutputRead[]>(`/api/ai/llm-outputs?limit=${limit}`),
  listThesisReviews: (thesisId: string) =>
    request<ThesisReviewRead[]>(`/api/theses/${thesisId}/reviews`),
  createThesisReview: (thesisId: string, payload: ThesisReviewCreate) =>
    request<ThesisReviewRead>(`/api/theses/${thesisId}/reviews`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  generateThesisDraft: (payload: {
    ticker: string;
    company_name?: string | null;
    user_context?: string | null;
    price_level?: string | null;
    position_level?: string | null;
  }) =>
    request<ThesisDraftResponse>("/api/ai/thesis-draft", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
};
