import { ArrowLeft, Plus, RefreshCw } from "lucide-react";
import { useEffect, useState } from "react";

import type { ThesisRead, ThesisReviewRead, ThesisStatus } from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

import { api } from "../api/client";

const statuses: ThesisStatus[] = ["ACTIVE", "WEAKENED", "INVALID", "EXITED"];

export function ThesisReviewsPage({ thesis, onBack, onChanged }: { thesis: ThesisRead; onBack: () => void; onChanged: () => Promise<void> }) {
  const [reviews, setReviews] = useState<ThesisReviewRead[]>([]);
  const [status, setStatus] = useState<ThesisStatus>(thesis.status);
  const [reviewNote, setReviewNote] = useState("");
  const [loading, setLoading] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);

  async function loadReviews() {
    setLoading(true);
    setNotice(null);
    try {
      setReviews(await api.listThesisReviews(thesis.id));
    } catch (err) {
      setNotice(err instanceof Error ? err.message : "review history를 불러오지 못했습니다.");
    } finally {
      setLoading(false);
    }
  }

  async function createReview() {
    if (!reviewNote.trim()) return;
    setLoading(true);
    setNotice(null);
    try {
      await api.createThesisReview(thesis.id, { status, review_note: reviewNote.trim() });
      setReviewNote("");
      await loadReviews();
      await onChanged();
    } catch (err) {
      setNotice(err instanceof Error ? err.message : "review를 저장하지 못했습니다.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadReviews();
  }, [thesis.id]);

  return (
    <section className="grid">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>{thesis.ticker} Review</h2>
            <p>{thesis.company_name ?? "-"}</p>
          </div>
          <Button variant="secondary" onClick={onBack} title="대시보드로 돌아가기">
            <ArrowLeft size={16} /> 돌아가기
          </Button>
        </div>

        {notice ? <div className="notice error">{notice}</div> : null}

        <div className="form-row">
          <label className="field">
            <span>Status</span>
            <select value={status} onChange={(event) => setStatus(event.target.value as ThesisStatus)}>
              {statuses.map((item) => <option key={item}>{item}</option>)}
            </select>
          </label>
        </div>

        <label className="field">
          <span>Review 메모</span>
          <textarea rows={7} value={reviewNote} onChange={(event) => setReviewNote(event.target.value)} />
        </label>

        <div className="button-row">
          <Button onClick={() => void createReview()} disabled={loading || !reviewNote.trim()} title="Review 저장">
            <Plus size={16} /> Review 추가
          </Button>
          <Button variant="secondary" onClick={() => void loadReviews()} disabled={loading} title="Review history 새로고침">
            <RefreshCw size={16} /> 새로고침
          </Button>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>Review 기록</h2>
            <p>{reviews.length}개 기록</p>
          </div>
        </div>
        <div className="timeline">
          {loading && reviews.length === 0 ? <p>불러오는 중...</p> : null}
          {!loading && reviews.length === 0 ? <p>아직 review 기록이 없습니다.</p> : null}
          {reviews.map((review) => (
            <article className="timeline-item" key={review.id}>
              <div>
                <span className={`status status-${review.status.toLowerCase()}`}>{review.status}</span>
                <time>{new Date(review.created_at).toLocaleString()}</time>
              </div>
              <p>{review.review_note}</p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
