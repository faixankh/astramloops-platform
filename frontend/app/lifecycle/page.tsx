'use client';
import { useState } from 'react';
import { apiPost } from '@/lib/api';
import { StatusBadge } from '@/components/StatusBadge';

export default function Lifecycle(){
  const [result,setResult] = useState<any>(null);
  const [loading,setLoading] = useState(false);
  async function run(){ setLoading(true); try { setResult(await apiPost('/api/v1/lifecycle/run', {dataset_path:'data/processed/training.csv', candidate_model:'gradient_boosting_v4', deployment_strategy:'canary', require_approval:true})); } finally { setLoading(false); } }
  return <main className="container"><section className="hero"><div className="eyebrow">Lifecycle orchestration</div><h1>Governed model release pipeline</h1><p>Run the complete path from dataset validation to feature materialization, training, registry, shadow evaluation, promotion gate, canary release, monitoring, and audit evidence.</p><button className="button blue" onClick={run}>{loading ? 'Running pipeline...' : 'Run lifecycle pipeline'}</button></section>{result ? <><div className="grid grid-2"><div className="card"><h2>Promotion decision</h2><p><StatusBadge status={result.promotion_decision.decision}/></p><pre>{JSON.stringify(result.promotion_decision.summary, null, 2)}</pre></div><div className="card"><h2>Evidence generated</h2><ul>{result.evidence.map((e:string)=><li key={e}>{e}</li>)}</ul></div></div><section className="card" style={{marginTop:24}}><h2>Execution stages</h2><div className="timeline">{result.stages.map((s:any)=><div className="timeline-item" key={s.stage}><span className="dot"/><div><h3>{s.stage}</h3><p>{s.description}</p><StatusBadge status={s.status}/></div></div>)}</div></section></> : <section className="card"><h2>Ready to execute</h2><p>The pipeline will call the backend lifecycle API and return a real execution trace.</p></section>}</main>
}
