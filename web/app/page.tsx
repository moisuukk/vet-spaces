"use client";

import { useEffect, useState } from "react";
import { getSpaces, querySpace, runAnalysis, Space } from "../lib/api";

export default function Page() {
  const [spaces, setSpaces] = useState<Space[]>([]);
  const [selected, setSelected] = useState<string>("all");
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<any>(null);

  useEffect(() => {
    getSpaces().then(setSpaces).catch(console.error);
  }, []);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setResults(null);
    try {
      if (selected === "all") {
        const data = await runAnalysis(null, text);
        setResults(data);
      } else {
        const data = await querySpace(selected, text);
        setResults({ results: [data], summary: "" });
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <form onSubmit={onSubmit} style={{ display: "grid", gap: 12 }}>
        <label>
          Пространство:
          <select
            value={selected}
            onChange={(e) => setSelected(e.target.value)}
            style={{ marginLeft: 8 }}
          >
            <option value="all">Все пространства</option>
            {spaces.map((s) => (
              <option key={s.id} value={s.id}>{s.name}</option>
            ))}
          </select>
        </label>
        <label>
          Клинический запрос / описание пациента:
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            rows={6}
            style={{ width: "100%", marginTop: 8 }}
            placeholder="Например: кошка, 3 года, рвота, анорексия, УЗИ показало..., анализ крови..., подозрение на..."
          />
        </label>
        <button disabled={!text || loading} type="submit">
          {loading ? "Запрос выполняется..." : "Отправить"}
        </button>
      </form>

      {results && (
        <div style={{ marginTop: 24 }}>
          {results.summary && (
            <div style={{ padding: 12, background: "#f6f6f6", borderRadius: 8, marginBottom: 16 }}>
              <strong>Сводка:</strong>
              <div style={{ whiteSpace: "pre-wrap" }}>{results.summary}</div>
            </div>
          )}
          <div style={{ display: "grid", gap: 12 }}>
            {results.results?.map((r: any, idx: number) => (
              <div key={idx} style={{ border: "1px solid #ddd", borderRadius: 8, padding: 12 }}>
                <div style={{ fontWeight: 600 }}>{r.space_name}</div>
                <div style={{ whiteSpace: "pre-wrap", marginTop: 8 }}>{r.answer}</div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
