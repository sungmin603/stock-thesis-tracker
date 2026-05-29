import { ChevronLeft, ChevronRight, RefreshCw, Search } from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import type { LLMOutputListResponse, LLMOutputRead } from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

import { api } from "../api/client";

const PAGE_SIZE = 10;

export function LLMAuditPage() {
  const [response, setResponse] = useState<LLMOutputListResponse>({ items: [], total: 0, limit: PAGE_SIZE, offset: 0, query: null });
  const [query, setQuery] = useState("");
  const [appliedQuery, setAppliedQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function loadOutputs(nextOffset = response.offset, nextQuery = appliedQuery) {
    setLoading(true);
    setError(null);
    try {
      setResponse(await api.listLLMOutputs({ limit: PAGE_SIZE, offset: nextOffset, query: nextQuery }));
    } catch (err) {
      setError(err instanceof Error ? err.message : "LLM audit 로그를 불러오지 못했습니다.");
    } finally {
      setLoading(false);
    }
  }

  function applySearch() {
    const trimmed = query.trim();
    setAppliedQuery(trimmed);
    void loadOutputs(0, trimmed);
  }

  useEffect(() => {
    void loadOutputs(0, "");
  }, []);

  const pageStart = response.total === 0 ? 0 : response.offset + 1;
  const pageEnd = Math.min(response.offset + response.items.length, response.total);
  const canGoPrev = response.offset > 0;
  const canGoNext = response.offset + response.limit < response.total;

  return (
    <section className="panel">
      <div className="panel-header">
        <div>
          <h2>LLM Audit</h2>
          <p>{pageStart}-{pageEnd} / 전체 {response.total}개</p>
        </div>
        <Button variant="secondary" onClick={() => void loadOutputs()} disabled={loading} title="Audit 로그 새로고침">
          <RefreshCw size={16} /> 새로고침
        </Button>
      </div>

      <div className="audit-toolbar">
        <div className="inline-form">
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="purpose, model, payload 검색" />
          <Button onClick={applySearch} disabled={loading} title="Audit 로그 검색">
            <Search size={16} /> 검색
          </Button>
        </div>
        <div className="pager">
          <Button variant="secondary" onClick={() => void loadOutputs(Math.max(0, response.offset - PAGE_SIZE))} disabled={!canGoPrev || loading} title="이전 페이지">
            <ChevronLeft size={16} /> 이전
          </Button>
          <Button variant="secondary" onClick={() => void loadOutputs(response.offset + PAGE_SIZE)} disabled={!canGoNext || loading} title="다음 페이지">
            다음 <ChevronRight size={16} />
          </Button>
        </div>
      </div>

      {appliedQuery ? <div className="notice">검색어: {appliedQuery}</div> : null}
      {error ? <div className="notice error">{error}</div> : null}

      <div className="audit-list">
        {loading && response.items.length === 0 ? <p>불러오는 중...</p> : null}
        {!loading && response.items.length === 0 ? <p>아직 기록된 LLM output이 없습니다.</p> : null}
        {response.items.map((output) => <AuditItem output={output} key={output.id} />)}
      </div>
    </section>
  );
}

function AuditItem({ output }: { output: LLMOutputRead }) {
  const diff = useMemo(() => summarizePayloadDiff(output.input_payload, output.output_payload), [output.input_payload, output.output_payload]);
  return (
    <article className="audit-item">
      <div className="audit-meta">
        <strong>{output.purpose}</strong>
        <span>{output.model_name ?? "모델 정보 없음"}</span>
        <time>{new Date(output.created_at).toLocaleString()}</time>
      </div>
      <details>
        <summary>상세 diff 보기</summary>
        <div className="diff-summary">
          <span>입력 전용 key: {diff.inputOnly.join(", ") || "-"}</span>
          <span>출력 전용 key: {diff.outputOnly.join(", ") || "-"}</span>
          <span>공통 key: {diff.shared.join(", ") || "-"}</span>
        </div>
        <div className="payload-grid">
          <section>
            <h3>입력 Payload</h3>
            <pre>{JSON.stringify(output.input_payload, null, 2)}</pre>
          </section>
          <section>
            <h3>출력 Payload</h3>
            <pre>{JSON.stringify(output.output_payload, null, 2)}</pre>
          </section>
        </div>
      </details>
    </article>
  );
}

function summarizePayloadDiff(input: Record<string, unknown>, output: Record<string, unknown>) {
  const inputKeys = Object.keys(input).sort();
  const outputKeys = Object.keys(output).sort();
  return {
    inputOnly: inputKeys.filter((key) => !outputKeys.includes(key)),
    outputOnly: outputKeys.filter((key) => !inputKeys.includes(key)),
    shared: inputKeys.filter((key) => outputKeys.includes(key)),
  };
}
