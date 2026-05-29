import type {
  LLMOutputListResponse,
  StockRead,
  StockSearchResponse,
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

function queryString(params: Record<string, string | number | null | undefined>) {
  const searchParams = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value !== null && value !== undefined && value !== "") {
      searchParams.set(key, String(value));
    }
  }
  const rendered = searchParams.toString();
  return rendered ? `?${rendered}` : "";
}

export const api = {
  getStock: (tickerOrName: string) => request<StockRead>(`/api/stocks/${encodeURIComponent(tickerOrName)}`),
  searchStocks: (query: string) => request<StockSearchResponse>(`/api/stocks/search${queryString({ query })}`),
  listTheses: () => request<ThesisRead[]>("/api/theses"),
  createThesis: (payload: ThesisCreate) =>
    request<ThesisRead>("/api/theses", { method: "POST", body: JSON.stringify(payload) }),
  getThesisDefaults: () => request<ThesisDefaultsResponse>("/api/ai/thesis-defaults"),
  listLLMOutputs: (params: { limit?: number; offset?: number; query?: string } = {}) =>
    request<LLMOutputListResponse>(`/api/ai/llm-outputs${queryString({ limit: params.limit ?? 20, offset: params.offset ?? 0, query: params.query })}`),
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
