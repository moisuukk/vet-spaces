export type Space = { id: string; name: string };

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000";

export async function getSpaces(): Promise<Space[]> {
  const r = await fetch(`${API_BASE}/api/spaces`, { cache: "no-store" });
  return r.json();
}

export async function querySpace(space_id: string, query: string) {
  const r = await fetch(`${API_BASE}/api/query`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ space_id, query }),
  });
  return r.json();
}

export async function runAnalysis(space_ids: string[] | null, patient_context: string) {
  const r = await fetch(`${API_BASE}/api/analysis`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ space_ids, patient_context }),
  });
  return r.json();
}
