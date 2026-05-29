import { render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";

import type { ThesisRead } from "@stock-thesis-tracker/shared-types";

import { DashboardPage } from "./DashboardPage";

const thesis: ThesisRead = {
  id: "11111111-1111-1111-1111-111111111111",
  ticker: "AAPL",
  company_name: "Apple Inc.",
  buy_reasons: ["Reason"],
  risk_factors: ["Risk"],
  exit_conditions: ["Exit"],
  expected_period: "1-3 years",
  target_price_note: null,
  position_level: "WATCHLIST",
  status: "ACTIVE",
  created_at: "2026-05-29T00:00:00Z",
  updated_at: "2026-05-29T00:00:00Z",
};

describe("DashboardPage", () => {
  it("renders saved theses", () => {
    render(<DashboardPage theses={[thesis]} loading={false} onRefresh={vi.fn()} onSelectThesis={vi.fn()} />);

    expect(screen.getByText("AAPL")).toBeInTheDocument();
    expect(screen.getByText("Apple Inc.")).toBeInTheDocument();
    expect(screen.getByText("WATCHLIST")).toBeInTheDocument();
    expect(screen.getByText("ACTIVE")).toBeInTheDocument();
  });

  it("renders an empty state", () => {
    render(<DashboardPage theses={[]} loading={false} onRefresh={vi.fn()} onSelectThesis={vi.fn()} />);

    expect(screen.getByText("아직 저장된 thesis가 없습니다.")).toBeInTheDocument();
  });
});
