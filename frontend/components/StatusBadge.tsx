export function StatusBadge({status}: {status: string}) {
  const s = status.toLowerCase();
  const cls = s.includes('prod') || s.includes('passed') || s.includes('healthy') || s.includes('approved') || s.includes('serving')
    ? 'status-green' : s.includes('warn') || s.includes('candidate') || s.includes('watch') || s.includes('canary') || s.includes('observ')
    ? 'status-amber' : 'status-red';
  return <span className={`badge ${cls}`}>{status}</span>;
}
