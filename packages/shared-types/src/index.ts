export type PositionLevel = "WATCHLIST" | "SMALL" | "MEDIUM" | "LARGE";
export type ThesisStatus = "ACTIVE" | "WEAKENED" | "INVALID" | "EXITED";

export interface StockRead {
  ticker: string;
  name: string | null;
  market: string | null;
  currency: string | null;
  current_price: number | null;
  previous_close: number | null;
  market_cap: number | null;
  sector: string | null;
  industry: string | null;
  summary: string | null;
}

export interface StockSearchResult {
  ticker: string;
  name: string | null;
  market: string | null;
  quote_type: string | null;
}

export interface StockSearchResponse {
  query: string;
  results: StockSearchResult[];
}

export interface ThesisDraft {
  buy_reasons: string[];
  risk_factors: string[];
  exit_conditions: string[];
  expected_period: string | null;
  review_checkpoints: string[];
  disclaimer: string;
}

export interface ThesisDraftResponse {
  ticker: string;
  draft: ThesisDraft;
}

export interface ThesisDefaultElement {
  key: string;
  label: string;
  items: string[];
}

export interface ThesisDefaultsResponse {
  elements: ThesisDefaultElement[];
  expected_period: string;
  disclaimer: string;
}

export interface ThesisRead {
  id: string;
  ticker: string;
  company_name: string | null;
  buy_reasons: string[];
  risk_factors: string[];
  exit_conditions: string[];
  expected_period: string | null;
  target_price_note: string | null;
  position_level: PositionLevel;
  status: ThesisStatus;
  created_at: string;
  updated_at: string;
}

export interface ThesisCreate {
  ticker: string;
  company_name?: string | null;
  buy_reasons: string[];
  risk_factors: string[];
  exit_conditions: string[];
  expected_period?: string | null;
  target_price_note?: string | null;
  position_level: PositionLevel;
  status: ThesisStatus;
}

export interface ThesisReviewRead {
  id: string;
  thesis_id: string;
  status: ThesisStatus;
  review_note: string;
  created_at: string;
}

export interface ThesisReviewCreate {
  status: ThesisStatus;
  review_note: string;
}

export interface LLMOutputRead {
  id: string;
  purpose: string;
  input_payload: Record<string, unknown>;
  output_payload: Record<string, unknown>;
  model_name: string | null;
  created_at: string;
}

export interface LLMOutputListResponse {
  items: LLMOutputRead[];
  total: number;
  limit: number;
  offset: number;
  query: string | null;
}
