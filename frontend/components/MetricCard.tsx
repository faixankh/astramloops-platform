import { StatusBadge } from './StatusBadge';
export function MetricCard({label, value, caption, status}: {label:string; value:string; caption:string; status?:string}){
  return <div className="card"><div className="label">{label}</div><div className="metric">{value}</div><p>{caption}</p>{status ? <StatusBadge status={status}/> : null}</div>
}
