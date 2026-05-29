import { ListChecks, Plus, Save, Search, Sparkles, X } from "lucide-react";
import { useEffect, useState } from "react";

import type {
  PositionLevel,
  StockRead,
  StockSearchResult,
  ThesisCreate,
  ThesisDefaultsResponse,
  ThesisRead,
} from "@stock-thesis-tracker/shared-types";
import { Button } from "@stock-thesis-tracker/ui";

import { api } from "../api/client";

const positionLevels: PositionLevel[] = ["WATCHLIST", "SMALL", "MEDIUM", "LARGE"];

type DraftState = {
  buy_reasons: string[];
  risk_factors: string[];
  exit_conditions: string[];
  expected_period: string;
  target_price_note: string;
  position_level: PositionLevel;
};

const emptyDraft: DraftState = {
  buy_reasons: [""],
  risk_factors: [""],
  exit_conditions: [""],
  expected_period: "",
  target_price_note: "",
  position_level: "WATCHLIST",
};

export function ThesisCreationPage({ onSaved }: { onSaved: (thesis: ThesisRead) => void }) {
  const [query, setQuery] = useState("");
  const [searchResults, setSearchResults] = useState<StockSearchResult[]>([]);
  const [stock, setStock] = useState<StockRead | null>(null);
  const [userContext, setUserContext] = useState("");
  const [draft, setDraft] = useState<DraftState>(emptyDraft);
  const [defaults, setDefaults] = useState<ThesisDefaultsResponse | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [busy, setBusy] = useState<"stock" | "draft" | "save" | null>(null);

  useEffect(() => {
    api.getThesisDefaults()
      .then((result) => setDefaults(result))
      .catch(() => setDefaults(null));
  }, []);

  function applyDefaults() {
    if (!defaults) return;
    setDraft({
      ...draft,
      buy_reasons: getDefaultItems(defaults, "buy_reasons"),
      risk_factors: getDefaultItems(defaults, "risk_factors"),
      exit_conditions: getDefaultItems(defaults, "exit_conditions"),
      expected_period: defaults.expected_period,
    });
    setNotice(defaults.disclaimer);
  }

  async function fetchStock() {
    const trimmed = query.trim();
    if (!trimmed) return;
    setBusy("stock");
    setNotice(null);
    setSearchResults([]);
    try {
      const search = await api.searchStocks(trimmed);
      setSearchResults(search.results);
      const exact = search.results.find((result) => result.ticker.toLowerCase() === trimmed.toLowerCase());
      const selected = exact ?? (search.results.length === 1 ? search.results[0] : null);
      if (selected) {
        await selectSearchResult(selected);
      } else if (search.results.length > 1) {
        setStock(null);
        setNotice("검색 결과에서 추적할 종목을 선택해주세요.");
      } else {
        setStock(await api.getStock(trimmed));
      }
    } catch (err) {
      try {
        setStock(await api.getStock(trimmed));
      } catch {
        setNotice(err instanceof Error ? err.message : "종목 정보를 불러오지 못했습니다.");
      }
    } finally {
      setBusy(null);
    }
  }

  async function selectSearchResult(result: StockSearchResult) {
    setBusy("stock");
    setNotice(null);
    try {
      const nextStock = await api.getStock(result.ticker);
      setStock(nextStock);
      setQuery(result.ticker);
      setSearchResults([]);
    } catch (err) {
      setNotice(err instanceof Error ? err.message : "종목 정보를 불러오지 못했습니다.");
    } finally {
      setBusy(null);
    }
  }

  async function generateDraft() {
    if (!stock) return;
    setBusy("draft");
    setNotice(null);
    try {
      const result = await api.generateThesisDraft({
        ticker: stock.ticker,
        company_name: stock.name,
        user_context: userContext || null,
        price_level: "around current price",
        position_level: draft.position_level,
      });
      setDraft({
        buy_reasons: result.draft.buy_reasons,
        risk_factors: result.draft.risk_factors,
        exit_conditions: result.draft.exit_conditions,
        expected_period: result.draft.expected_period ?? "",
        target_price_note: "",
        position_level: draft.position_level,
      });
      setNotice(result.draft.disclaimer);
    } catch (err) {
      setNotice(err instanceof Error ? err.message : "thesis draft를 생성하지 못했습니다.");
    } finally {
      setBusy(null);
    }
  }

  async function saveThesis() {
    if (!stock) return;
    setBusy("save");
    setNotice(null);
    const payload: ThesisCreate = {
      ticker: stock.ticker,
      company_name: stock.name,
      buy_reasons: cleanList(draft.buy_reasons),
      risk_factors: cleanList(draft.risk_factors),
      exit_conditions: cleanList(draft.exit_conditions),
      expected_period: draft.expected_period || null,
      target_price_note: draft.target_price_note || null,
      position_level: draft.position_level,
      status: "ACTIVE",
    };
    try {
      onSaved(await api.createThesis(payload));
    } catch (err) {
      setNotice(err instanceof Error ? err.message : "thesis를 저장하지 못했습니다.");
    } finally {
      setBusy(null);
    }
  }

  return (
    <section className="grid">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>종목 조회</h2>
            <p>티커 또는 회사명으로 검색</p>
          </div>
        </div>
        <div className="inline-form">
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="AAPL, Apple, Samsung, 005930.KS" />
          <Button onClick={() => void fetchStock()} disabled={busy === "stock"} title="종목 정보 가져오기">
            <Search size={16} /> 조회
          </Button>
        </div>

        {searchResults.length > 0 ? (
          <div className="search-results">
            {searchResults.map((result) => (
              <button key={result.ticker} onClick={() => void selectSearchResult(result)} title={`${result.ticker} 선택`}>
                <strong>{result.ticker}</strong>
                <span>{result.name ?? "회사명 없음"}</span>
                <small>{[result.market, result.quote_type].filter(Boolean).join(" · ")}</small>
              </button>
            ))}
          </div>
        ) : null}

        {stock ? (
          <dl className="stock-facts">
            <div><dt>Ticker</dt><dd>{stock.ticker}</dd></div>
            <div><dt>회사명</dt><dd>{stock.name ?? "-"}</dd></div>
            <div><dt>Market</dt><dd>{stock.market ?? "-"}</dd></div>
            <div><dt>통화</dt><dd>{stock.currency ?? "-"}</dd></div>
            <div><dt>현재가</dt><dd>{formatMoney(stock.current_price, stock.currency)}</dd></div>
            <div><dt>전일 종가</dt><dd>{formatMoney(stock.previous_close, stock.currency)}</dd></div>
            <div><dt>시가총액</dt><dd>{formatNumber(stock.market_cap)}</dd></div>
            <div><dt>Sector</dt><dd>{stock.sector ?? "-"}</dd></div>
            <div><dt>Industry</dt><dd>{stock.industry ?? "-"}</dd></div>
          </dl>
        ) : null}

        <label className="field">
          <span>투자 메모/관심 배경</span>
          <textarea value={userContext} onChange={(event) => setUserContext(event.target.value)} rows={5} />
        </label>

        <div className="button-row">
          <Button onClick={() => void generateDraft()} disabled={!stock || busy === "draft"} title="Thesis draft 생성">
            <Sparkles size={16} /> Draft 생성
          </Button>
          <Button variant="secondary" onClick={applyDefaults} disabled={!defaults} title="기본 문구 불러오기">
            <ListChecks size={16} /> 기본 문구
          </Button>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <div>
            <h2>수정 가능한 Draft</h2>
            <p>저장 시 기본 status는 ACTIVE입니다</p>
          </div>
          <Button onClick={() => void saveThesis()} disabled={!stock || busy === "save"} title="Thesis 저장">
            <Save size={16} /> 저장
          </Button>
        </div>

        {notice ? <div className="notice">{notice}</div> : null}

        <EditableList title="Thesis 후보 근거" values={draft.buy_reasons} onChange={(values) => setDraft({ ...draft, buy_reasons: values })} />
        <EditableList title="Risk 요인" values={draft.risk_factors} onChange={(values) => setDraft({ ...draft, risk_factors: values })} />
        <EditableList title="Exit/무효화 조건" values={draft.exit_conditions} onChange={(values) => setDraft({ ...draft, exit_conditions: values })} />

        <div className="form-row">
          <label className="field">
            <span>예상 점검 기간</span>
            <input value={draft.expected_period} onChange={(event) => setDraft({ ...draft, expected_period: event.target.value })} />
          </label>
          <label className="field">
            <span>Position level</span>
            <select value={draft.position_level} onChange={(event) => setDraft({ ...draft, position_level: event.target.value as PositionLevel })}>
              {positionLevels.map((level) => <option key={level}>{level}</option>)}
            </select>
          </label>
        </div>

        <label className="field">
          <span>가격 관련 메모</span>
          <input value={draft.target_price_note} onChange={(event) => setDraft({ ...draft, target_price_note: event.target.value })} />
        </label>

        {defaults ? <DefaultPromptList defaults={defaults} /> : null}
      </div>
    </section>
  );
}

function EditableList({ title, values, onChange }: { title: string; values: string[]; onChange: (values: string[]) => void }) {
  return (
    <div className="list-editor">
      <div className="list-title">
        <h3>{title}</h3>
        <button title={`${title} 추가`} onClick={() => onChange([...values, ""])}>
          <Plus size={16} />
        </button>
      </div>
      {values.map((value, index) => (
        <div className="list-row" key={`${title}-${index}`}>
          <textarea
            value={value}
            rows={2}
            onChange={(event) => {
              const next = [...values];
              next[index] = event.target.value;
              onChange(next);
            }}
          />
          <button title={`${title} 삭제`} onClick={() => {
            const next = values.filter((_, itemIndex) => itemIndex !== index);
            onChange(next.length > 0 ? next : [""]);
          }}>
            <X size={16} />
          </button>
        </div>
      ))}
    </div>
  );
}

function DefaultPromptList({ defaults }: { defaults: ThesisDefaultsResponse }) {
  return (
    <details className="defaults-panel">
      <summary>기본 tracking 문구</summary>
      {defaults.elements.map((element) => (
        <section key={element.key}>
          <h3>{element.label}</h3>
          <ul>
            {element.items.map((item) => <li key={item}>{item}</li>)}
          </ul>
        </section>
      ))}
    </details>
  );
}

function getDefaultItems(defaults: ThesisDefaultsResponse, key: string) {
  return defaults.elements.find((element) => element.key === key)?.items ?? [""];
}

function cleanList(values: string[]) {
  return values.map((value) => value.trim()).filter(Boolean);
}

function formatMoney(value: number | null, currency: string | null) {
  if (value === null) return "-";
  return `${currency ?? ""} ${value.toLocaleString()}`.trim();
}

function formatNumber(value: number | null) {
  return value === null ? "-" : value.toLocaleString();
}
