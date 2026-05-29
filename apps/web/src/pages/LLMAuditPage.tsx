import { RefreshCw } from "lucide-react";
import { useEffect, useState } from "react";

import type { LLMOutputRead } from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

import { api } from "../api/client";

export function LLMAuditPage() {
  const [outputs, setOutputs] = useState<LLMOutputRead[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function loadOutputs() {
    setLoading(true);
    setError(null);
    try {
      setOutputs(await api.listLLMOutputs(50));
    } catch (err) {
      setError(err instanceof Error ? err.message : "LLM audit 로그를 불러오지 못했습니다.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadOutputs();
  }, []);

  return (
    <section className="panel">
      <div className="panel-header">
        <div>
          <h2>LLM Audit</h2>
          <p>최근 LLM output {outputs.length}개</p>
        </div>
        <Button variant="secondary" onClick={() => void loadOutputs()} disabled={loading} title="Audit 로그 새로고침">
          <RefreshCw size={16} /> 새로고침
        </Button>
      </div>

      {error ? <div className="notice error">{error}</div> : null}

      <div className="audit-list">
        {loading && outputs.length === 0 ? <p>불러오는 중...</p> : null}
        {!loading && outputs.length === 0 ? <p>아직 기록된 LLM output이 없습니다.</p> : null}
        {outputs.map((output) => (
          <article className="audit-item" key={output.id}>
            <div className="audit-meta">
              <strong>{output.purpose}</strong>
              <span>{output.model_name ?? "모델 정보 없음"}</span>
              <time>{new Date(output.created_at).toLocaleString()}</time>
            </div>
            <details>
              <summary>Payload 보기</summary>
              <pre>{JSON.stringify({ input: output.input_payload, output: output.output_payload }, null, 2)}</pre>
            </details>
          </article>
        ))}
      </div>
    </section>
  );
}
