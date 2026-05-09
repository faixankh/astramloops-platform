export const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://127.0.0.1:8000';
export const API_KEY = 'demo-mlops-key';

export async function apiGet(path: string) {
  const res = await fetch(`${API_BASE}${path}`, { headers: { 'x-api-key': API_KEY }, cache: 'no-store' });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function apiPost(path: string, body: unknown = {}) {
  const res = await fetch(`${API_BASE}${path}`, { method:'POST', headers: { 'Content-Type':'application/json', 'x-api-key': API_KEY }, body: JSON.stringify(body) });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
