import { ArrowLeft, Plus, RefreshCw } from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import type { ThesisRead, ThesisReviewRead, ThesisStatus } from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

import { api } from "../api/client";

const statuses: ThesisStatus[] = ["ACTIVE", "WEAKENED", "INVALID", "EXITED"];
type ReviewFilter = "ALL" | ThesisStatus;

export function ThesisReviewsPage({ thesis, onBack, onChanged }: { thesis: ThesisRead; onBack: () => void; onChanged: () => Promise<void> }) {
  const [reviews, setReviews] = useState<ThesisReviewRead[]>([]);
  const [status, setStatus] = useState<ThesisStatus>(thesis.status);
  const [filter, setFilter] = useState<ReviewFilter>("ALL");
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

  const analytics = useMemo(() => buildReviewAnalytics(reviews), [reviews]);
  const filteredReviews = filter === "ALL" ? reviews : reviews.filter((review) => review.status === filter);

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

        <div className="analytics-grid">
          <Metric label="최근 Status" value={analytics.latestStatus ?? thesis.status} />
          <Metric label="Status 전환" value={`${analytics.transitionCount}회`} />
          <Metric label="Review 수" value={`${reviews.length}개`} />
          <Metric label="최근 기록" value={analytics.latestDate ? new Date(analytics.latestDate).toLocaleDateString() : "-"} />
        </div>

        <div className="status-counts">
          {statuses.map((item) => (
            <span className={`status status-${item.toLowerCase()}`} key={item}>{item} {analytics.counts[item] ?? 0}</span>
          ))}
        </div>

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
            <p>{filteredReviews.length}개 표시 / 전체 {reviews.length}개</p>
          </div>
          <label className="compact-field">
            <span>Filter</span>
            <select value={filter} onChange={(event) => setFilter(event.target.value as ReviewFilter)}>
              <option value="ALL">전체</option>
              {statuses.map((item) => <option key={item}>{item}</option>)}
            </select>
          </label>
        </div>
        <div className="timeline">
          {loading && reviews.length === 0 ? <p>불러오는 중...</p> : null}
          {!loading && reviews.length === 0 ? <p>아직 review 기록이 없습니다.</p> : null}
          {!loading && reviews.length > 0 && filteredReviews.length === 0 ? <p>선택한 filter에 해당하는 기록이 없습니다.</p> : null}
          {filteredReviews.map((review) => (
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

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function buildReviewAnalytics(reviews: ThesisReviewRead[]) {
  const ordered = [...reviews].sort((a, b) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime());
  const counts = statuses.reduce<Record<ThesisStatus, number>>((acc, item) => {
    acc[item] = 0;
    return acc;
  }, {} as Record<ThesisStatus, number>);
  for (const review of reviews) {
    counts[review.status] += 1;
  }
  let transitionCount = 0;
  for (let index = 1; index < ordered.length; index += 1) {
    if (ordered[index - 1].status !== ordered[index].status) {
      transitionCount += 1;
    }
  }
  const latest = ordered.length > 0 ? ordered[ordered.length - 1] : undefined;
  return {
    counts,
    transitionCount,
    latestStatus: latest?.status,
    latestDate: latest?.created_at,
  };
}
