import { RefreshCw } from "lucide-react";

import type { ThesisRead } from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

interface DashboardPageProps {
  theses: ThesisRead[];
  loading: boolean;
  onRefresh: () => Promise<void>;
  onSelectThesis: (thesis: ThesisRead) => void;
}

export function DashboardPage({ theses, loading, onRefresh, onSelectThesis }: DashboardPageProps) {
  return (
    <section className="panel">
      <div className="panel-header">
        <div>
          <h2>Thesis 목록</h2>
          <p>저장된 thesis {theses.length}개</p>
        </div>
        <Button variant="secondary" onClick={() => void onRefresh()} disabled={loading} title="Thesis 목록 새로고침">
          <RefreshCw size={16} /> 새로고침
        </Button>
      </div>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Ticker</th>
              <th>회사</th>
              <th>Position</th>
              <th>Status</th>
              <th>생성일</th>
              <th>Review</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr>
                <td colSpan={6}>불러오는 중...</td>
              </tr>
            ) : theses.length === 0 ? (
              <tr>
                <td colSpan={6}>아직 저장된 thesis가 없습니다.</td>
              </tr>
            ) : (
              theses.map((thesis) => (
                <tr key={thesis.id}>
                  <td className="ticker">{thesis.ticker}</td>
                  <td>{thesis.company_name ?? "-"}</td>
                  <td>
                    <span className="pill">{thesis.position_level}</span>
                  </td>
                  <td>
                    <span className={`status status-${thesis.status.toLowerCase()}`}>{thesis.status}</span>
                  </td>
                  <td>{new Date(thesis.created_at).toLocaleDateString()}</td>
                  <td>
                    <Button variant="ghost" onClick={() => onSelectThesis(thesis)} title="Review history 열기">
                      열기
                    </Button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}
