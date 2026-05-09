const images = [
  ['Dashboard overview','/evidence/01_dashboard_overview.png'],
  ['Lifecycle architecture','/evidence/01_ml_lifecycle_architecture.png'],
  ['Experiment comparison','/evidence/01_experiment_comparison.png'],
  ['Drift scorecard','/evidence/03_drift_scorecard.png'],
  ['Canary rollout','/evidence/05_canary_rollout_simulation.png'],
  ['Feature store and lineage','/evidence/04_feature_store_and_lineage.png'],
  ['SLO burn rate','/evidence/10_slo_burn_rate.png'],
  ['Model lineage DAG','/evidence/12_model_lineage_dag.png'],
  ['Governance matrix','/evidence/06_release_governance_matrix.png'],
  ['Evidence wall','/evidence/06_evidence_wall.png'],
];
export default function Evidence(){ return <main className="container"><section className="hero"><div className="eyebrow">Evidence package</div><h1>Proof assets for GitHub reviewers</h1><p>Charts, screenshots, infographics, benchmark tables, validation reports, drift reports, audit logs, model cards, and reproducibility instructions are included inside the repository.</p></section><div className="grid grid-2">{images.map(([title,src])=><section className="card" key={src}><h2>{title}</h2><img className="evidence" src={src}/></section>)}</div></main> }
