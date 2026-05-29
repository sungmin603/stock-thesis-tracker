import { BarChart3, FilePlus2, ScrollText } from "lucide-react";
import { useEffect, useState } from "react";

import type { ThesisRead } from "@stock-thesis-tracker/shared-types";

import { api } from "../api/client";
import { DashboardPage } from "../pages/DashboardPage";
import { LLMAuditPage } from "../pages/LLMAuditPage";
import { ThesisCreationPage } from "../pages/ThesisCreationPage";
import { ThesisReviewsPage } from "../pages/ThesisReviewsPage";

type View = "dashboard" | "create" | "reviews" | "audit";

export function App() {
  const [view, setView] = useState<View>("dashboard");
  const [theses, setTheses] = useState<ThesisRead[]>([]);
  const [selectedThesis, setSelectedThesis] = useState<ThesisRead | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function loadTheses() {
    setLoading(true);
    setError(null);
    try {
      const next = await api.listTheses();
      setTheses(next);
      setSelectedThesis((current) => current ? next.find((thesis) => thesis.id === current.id) ?? current : current);
    } catch (err) {
      setError(err instanceof Error ? err.message : "thesis 목록을 불러오지 못했습니다.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadTheses();
  }, []);

  return (
    <main className="shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">투자 판단 기록</p>
          <h1>Stock Thesis Tracker</h1>
        </div>
        <nav className="segmented" aria-label="주요 화면">
          <button className={view === "dashboard" ? "active" : ""} onClick={() => setView("dashboard")}>
            <BarChart3 size={16} /> 대시보드
          </button>
          <button className={view === "create" ? "active" : ""} onClick={() => setView("create")}>
            <FilePlus2 size={16} /> 새 Thesis
          </button>
          <button className={view === "audit" ? "active" : ""} onClick={() => setView("audit")}>
            <ScrollText size={16} /> LLM Audit
          </button>
        </nav>
      </header>

      {error ? <div className="notice error">{error}</div> : null}

      {view === "dashboard" ? (
        <DashboardPage
          theses={theses}
          loading={loading}
          onRefresh={loadTheses}
          onSelectThesis={(thesis) => {
            setSelectedThesis(thesis);
            setView("reviews");
          }}
        />
      ) : null}

      {view === "create" ? (
        <ThesisCreationPage
          onSaved={(thesis) => {
            setTheses((current) => [thesis, ...current]);
            setView("dashboard");
          }}
        />
      ) : null}

      {view === "reviews" && selectedThesis ? (
        <ThesisReviewsPage thesis={selectedThesis} onBack={() => setView("dashboard")} onChanged={loadTheses} />
      ) : null}

      {view === "audit" ? <LLMAuditPage /> : null}
    </main>
  );
}
