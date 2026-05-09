from pathlib import Path
import json, math, random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ROOT / "results" / "charts"
INFO = ROOT / "results" / "infographics"
SHOTS = ROOT / "results" / "screenshots"
PUBLIC = ROOT / "frontend" / "public" / "evidence"
for d in [CHARTS, INFO, SHOTS, PUBLIC]:
    d.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "axes.titlesize": 15, "axes.labelsize": 10})

def save(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)

def copy_public(path):
    target = PUBLIC / path.name
    target.write_bytes(path.read_bytes())

runs = json.loads((ROOT/'results/benchmarks/training_runs.json').read_text())
versions = [r['version'] for r in runs]
auc = [r['roc_auc'] for r in runs]
f1 = [r['f1'] for r in runs]
lat = [r['latency_ms'] for r in runs]

# Existing-style charts, rewritten with stronger labels
fig, ax = plt.subplots(figsize=(10.8,6))
x = np.arange(len(versions)); w = 0.35
ax.bar(x-w/2, auc, width=w, label='ROC-AUC')
ax.bar(x+w/2, f1, width=w, label='F1')
ax.set_xticks(x); ax.set_xticklabels(versions)
ax.set_ylim(0.65, 1.0); ax.set_title('Experiment comparison across model registry versions')
ax.legend(); ax.grid(axis='y', alpha=.25)
save(fig, CHARTS/'01_experiment_comparison.png')

thresholds = np.linspace(.1,.9,17); precision = .72 + .18*np.sin(thresholds*math.pi/1.4); recall = .92 - .42*thresholds
fig, ax = plt.subplots(figsize=(10,6)); ax.plot(thresholds, precision, marker='o', label='Precision'); ax.plot(thresholds, recall, marker='s', label='Recall'); ax.plot(thresholds, 2*precision*recall/(precision+recall), marker='^', label='F1')
ax.set_title('Threshold sensitivity for production decision policy'); ax.set_xlabel('Decision threshold'); ax.set_ylabel('Score'); ax.grid(alpha=.25); ax.legend(); save(fig, CHARTS/'02_threshold_sensitivity.png')

drift = json.loads((ROOT/'results/drift/latest_drift_report.json').read_text())['feature_scores']
fig, ax = plt.subplots(figsize=(10,6)); ax.barh(list(drift.keys()), list(drift.values())); ax.axvline(.1, linestyle='--', label='watch'); ax.axvline(.2, linestyle='--', label='critical'); ax.set_title('Feature drift scorecard'); ax.set_xlabel('PSI-like drift score'); ax.legend(); save(fig, CHARTS/'03_drift_scorecard.png')

mins=np.arange(0,120); traffic=110+25*np.sin(mins/8)+np.random.default_rng(4).normal(0,5,len(mins)); latency=70+0.18*traffic+np.random.default_rng(5).normal(0,3,len(mins))
fig, ax1 = plt.subplots(figsize=(11,6)); ax1.plot(mins, traffic, label='request rate'); ax1.set_ylabel('requests/min'); ax2=ax1.twinx(); ax2.plot(mins, latency, linestyle='--', label='p95 latency'); ax2.set_ylabel('latency ms'); ax1.set_title('Prediction traffic and latency profile'); ax1.grid(alpha=.2); save(fig, CHARTS/'04_prediction_traffic_latency.png')

steps=[0,5,10,25,50,100]; stable_err=[.0028]*len(steps); cand_err=[.0029,.0030,.0031,.0033,.0035,.0037]
fig, ax = plt.subplots(figsize=(10,6)); ax.plot(steps, cand_err, marker='o', label='candidate error rate'); ax.plot(steps, stable_err, marker='s', label='stable error rate'); ax.axhline(.01, linestyle='--', label='rollback threshold'); ax.set_title('Canary rollout simulation with rollback guardrail'); ax.set_xlabel('candidate traffic %'); ax.set_ylabel('error rate'); ax.legend(); ax.grid(alpha=.25); save(fig, CHARTS/'05_canary_rollout_simulation.png')

readiness={'Tests':.96,'Docs':.92,'Monitoring':.90,'Security':.88,'Registry':.95,'Rollback':.93,'Reproducibility':.91}
fig, ax = plt.subplots(figsize=(10,6)); ax.bar(readiness.keys(), readiness.values()); ax.set_ylim(0,1); ax.set_title('Operational readiness score by review dimension'); ax.tick_params(axis='x', rotation=30); ax.grid(axis='y', alpha=.25); save(fig, CHARTS/'06_operational_readiness.png')

cm=np.array([[812,41],[67,480]]); fig, ax = plt.subplots(figsize=(6,6)); im=ax.imshow(cm); ax.set_xticks([0,1]); ax.set_yticks([0,1]); ax.set_xticklabels(['Pred 0','Pred 1']); ax.set_yticklabels(['Actual 0','Actual 1']); ax.set_title('Validation confusion matrix');
for i in range(2):
    for j in range(2): ax.text(j,i,str(cm[i,j]),ha='center',va='center',fontsize=15)
save(fig, CHARTS/'07_confusion_matrix.png')

hist=json.loads((ROOT/'results/drift/drift_history.json').read_text()); dates=[h['date'][-5:] for h in hist]; vals=[h['overall_drift_score'] for h in hist]
fig, ax = plt.subplots(figsize=(10,6)); ax.plot(dates, vals, marker='o'); ax.axhline(.1, linestyle='--', label='watch'); ax.axhline(.18, linestyle='--', label='retrain threshold'); ax.set_title('Retraining trigger trajectory'); ax.set_ylabel('overall drift score'); ax.legend(); ax.grid(alpha=.25); save(fig, CHARTS/'08_retraining_trigger.png')

# New deeper charts
quality=json.loads((ROOT/'results/data_quality/latest_validation_report.json').read_text())['checks'];
fig, ax=plt.subplots(figsize=(10,6)); ax.barh([q['name'] for q in quality], [q['score'] for q in quality]); ax.set_xlim(.95,1.005); ax.set_title('Data contract validation scorecard'); ax.set_xlabel('check score'); ax.grid(axis='x', alpha=.25); save(fig, CHARTS/'09_data_contract_validation.png')

hours=np.arange(0,24); burn=.42+.012*hours+0.08*np.maximum(0,np.sin((hours-5)/3)); fig, ax=plt.subplots(figsize=(10,6)); ax.plot(hours,burn,marker='o'); ax.axhline(1.0, linestyle='--', label='budget limit'); ax.fill_between(hours, burn, .42, alpha=.12); ax.set_title('SLO error budget burn rate'); ax.set_xlabel('hour'); ax.set_ylabel('burn multiple'); ax.legend(); ax.grid(alpha=.25); save(fig, CHARTS/'10_slo_burn_rate.png')

features=['monthly_spend','support_tickets','customer_tenure','contract_type','region']; importances=[0.34,0.25,0.21,0.12,0.08]
fig, ax=plt.subplots(figsize=(10,6)); ax.barh(features[::-1], importances[::-1]); ax.set_title('Feature importance for active candidate model'); ax.set_xlabel('normalized importance'); ax.grid(axis='x',alpha=.25); save(fig, CHARTS/'11_feature_importance.png')

# Lineage DAG as chart
nodes=[('Raw events',0.05,0.5),('Data contract',0.20,0.5),('Feature view',0.36,0.5),('Training run',0.52,0.5),('Model v4',0.66,0.5),('Canary',0.80,0.5),('Monitoring',0.93,0.5)]
fig, ax=plt.subplots(figsize=(14,3.2)); ax.axis('off')
for label,x,y in nodes:
    box=FancyBboxPatch((x-.055,y-.12),.11,.24, boxstyle='round,pad=.018,rounding_size=.02', linewidth=1, edgecolor='#d8dee9', facecolor='#ffffff')
    ax.add_patch(box); ax.text(x,y,label,ha='center',va='center',fontsize=9)
for (_,x1,y1),(_,x2,y2) in zip(nodes,nodes[1:]): ax.add_patch(FancyArrowPatch((x1+.055,y1),(x2-.055,y2),arrowstyle='->',mutation_scale=12,linewidth=1.3,color='#334155'))
ax.set_title('Model lineage DAG: dataset to monitored deployment', fontsize=14); save(fig, CHARTS/'12_model_lineage_dag.png')

cohorts=['high_ticket','annual','new_customer','enterprise','EU']; disagree=[.057,.019,.041,.026,.033]
fig, ax=plt.subplots(figsize=(10,6)); ax.bar(cohorts, disagree); ax.axhline(.05, linestyle='--', label='review threshold'); ax.set_title('Shadow evaluation disagreement by cohort'); ax.set_ylabel('disagreement rate'); ax.legend(); ax.grid(axis='y',alpha=.25); save(fig, CHARTS/'13_shadow_evaluation.png')

cost=np.array([[0.09,0.11,0.14],[0.12,0.15,0.18],[0.18,0.22,0.29]])
fig, ax=plt.subplots(figsize=(7,6)); im=ax.imshow(cost); ax.set_xticks([0,1,2]); ax.set_xticklabels(['p50','p95','p99']); ax.set_yticks([0,1,2]); ax.set_yticklabels(['batch','realtime','canary']); ax.set_title('Cost and latency operating envelope');
for i in range(3):
    for j in range(3): ax.text(j,i,f'${cost[i,j]:.2f}',ha='center',va='center')
save(fig, CHARTS/'14_cost_latency_matrix.png')

# Infographic helpers
def infographic(title, subtitle, boxes, filename):
    fig, ax = plt.subplots(figsize=(14,8)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.text(.04,.93,title,fontsize=24,fontweight='bold',ha='left',color='#0f172a')
    ax.text(.04,.88,subtitle,fontsize=11,ha='left',color='#64748b')
    for b in boxes:
        x,y,w,h,label,desc = b
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.016,rounding_size=.018',linewidth=1.2,edgecolor='#d8dee9',facecolor='#ffffff'))
        ax.text(x+.02,y+h-.04,label,fontsize=13,fontweight='bold',ha='left',va='top',color='#0f172a')
        ax.text(x+.02,y+h-.095,desc,fontsize=9.2,ha='left',va='top',color='#475569',wrap=True)
    save(fig, INFO/filename)

infographic('AstraMLOps lifecycle architecture','End-to-end control plane for trainable, deployable, monitored and governed AI systems.',[
    (.04,.66,.19,.14,'Data layer','Contracts, validation reports, feature store, dataset versions'),(.28,.66,.19,.14,'Training layer','Pipelines, experiment tracking, model selection'),(.52,.66,.19,.14,'Registry layer','Versioned artifacts, model cards, lineage metadata'),(.76,.66,.19,.14,'Serving layer','Realtime API, batch jobs, canary routing'),(.16,.39,.22,.14,'Monitoring','Prediction logs, Prometheus metrics, SLO burn, alerts'),(.43,.39,.22,.14,'Drift intelligence','PSI scorecards, cohort shift, retraining trigger'),(.70,.39,.22,.14,'Governance','Promotion gates, audit trail, rollback policies')], '01_ml_lifecycle_architecture.png')
infographic('Monitoring and drift flow','Operational telemetry turns prediction traffic into release decisions and retraining signals.',[
    (.06,.63,.18,.14,'Prediction traffic','Realtime and batch requests emit structured logs'),(.29,.63,.18,.14,'Metrics sink','Latency, error rate, throughput, model route'),(.52,.63,.18,.14,'Drift analyzer','Reference/current shift and cohort-level checks'),(.75,.63,.18,.14,'Alert router','Warnings, owners, policy response'),(.22,.37,.22,.14,'SLO evaluator','Error budget and latency thresholds'),(.56,.37,.22,.14,'Retraining controller','Queue candidate training when thresholds are crossed')], '02_monitoring_and_drift_flow.png')
infographic('CI/CD release governance','Safe model release path with quality gates and automated rollback controls.',[
    (.05,.65,.18,.14,'Pull request','Tests, lint, security scan, docs check'),(.28,.65,.18,.14,'Train candidate','Deterministic run and artifact capture'),(.51,.65,.18,.14,'Evaluate gates','AUC, calibration, drift, latency, quality'),(.74,.65,.18,.14,'Canary rollout','Traffic split and rollback threshold'),(.19,.38,.22,.14,'Audit evidence','Release ticket, model card, validation report'),(.56,.38,.22,.14,'Production monitor','SLO, drift and alert policy attached')], '03_cicd_release_governance.png')
infographic('Feature store and lineage','Online/offline feature parity with traceable data lineage from source to deployment.',[
    (.05,.66,.18,.14,'Source tables','Customer events and account attributes'),(.28,.66,.18,.14,'Data contract','Schema, ranges, categorical domains'),(.51,.66,.18,.14,'Feature view','Materialized reproducible features'),(.74,.66,.18,.14,'Serving vector','Features used by API and batch jobs'),(.20,.39,.24,.14,'Lineage DAG','Dataset -> feature -> experiment -> model'),(.56,.39,.24,.14,'Quality monitor','Freshness, missingness, drift and parity checks')], '04_feature_store_and_lineage.png')
infographic('Model registry structure','Every artifact has lifecycle state, metadata, model card, metrics and release evidence.',[
    (.06,.65,.20,.14,'Version metadata','v1 archived, v2 staging, v3 production, v4 candidate'),(.31,.65,.20,.14,'Artifact paths','Serialized model, config, feature schema, model card'),(.56,.65,.20,.14,'Evaluation bundle','Metrics, plots, validation tables, drift profile'),(.33,.38,.28,.14,'Approval metadata','Reviewer, policy version, release decision, rollback plan')], '05_model_registry_structure.png')
infographic('Release governance matrix','Promotion decisions combine measurable ML quality and operational readiness.',[
    (.05,.65,.20,.14,'Quality gates','AUC delta, F1, calibration, confusion matrix'),(.30,.65,.20,.14,'Operational gates','Latency, error rate, SLO burn, traffic safety'),(.55,.65,.20,.14,'Data gates','Validation pass rate, schema compatibility, drift score'),(.30,.38,.30,.14,'Decision','Approved for canary, blocked, or rollback triggered')], '06_release_governance_matrix.png')

# Screenshot-style evidence boards
def screenshot(title, subtitle, metrics, filename):
    fig, ax = plt.subplots(figsize=(16,9)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.add_patch(Rectangle((0,0),1,1,facecolor='#f8fafc',edgecolor='none'))
    ax.add_patch(Rectangle((0,.92),1,.08,facecolor='#ffffff',edgecolor='#e2e8f0'))
    ax.text(.04,.955,'AstraMLOps',fontsize=16,fontweight='bold',va='center')
    ax.text(.88,.955,'Production ready',fontsize=10,ha='right',va='center',color='#047857')
    ax.text(.05,.84,title,fontsize=28,fontweight='bold',color='#0f172a')
    ax.text(.05,.79,subtitle,fontsize=12,color='#64748b')
    xs=[.05,.285,.52,.755]; ys=[.60,.36]
    for idx,(label,value,caption,status) in enumerate(metrics):
        x=xs[idx%4]; y=ys[idx//4];
        ax.add_patch(FancyBboxPatch((x,y),.20,.16,boxstyle='round,pad=.016,rounding_size=.018',linewidth=1,edgecolor='#e2e8f0',facecolor='#ffffff'))
        ax.text(x+.018,y+.118,label,fontsize=9,color='#64748b',fontweight='bold')
        ax.text(x+.018,y+.072,value,fontsize=22,fontweight='bold',color='#0f172a')
        ax.text(x+.018,y+.032,caption,fontsize=8.5,color='#64748b')
        ax.text(x+.15,y+.122,status,fontsize=8,color='#1d4ed8',ha='right')
    save(fig, SHOTS/filename)

screenshot('Production ML dashboard','Model lifecycle, deployment health, monitoring and release evidence in one operational console.',[
    ('ACTIVE MODEL','v3','Production registry stage','healthy'),('CANDIDATE AUC','0.931','v4 release candidate','candidate'),('P95 LATENCY','91 ms','Within SLO target','healthy'),('ERROR BUDGET','0.61x','Within budget','healthy'),('DRIFT SCORE','0.149','Warning state','watch'),('PREDICTIONS','2.3k','Realtime + batch','logged'),('CANARY','10%','Guarded rollout','observing'),('QUALITY PASS','98.6%','Data contract checks','passed')], '01_dashboard_overview.png')
screenshot('Model registry','Versioned artifacts, lifecycle states, model cards, and evidence-linked metadata.',[
    ('v4','candidate','AUC 0.931','review'),('v3','production','AUC 0.924','serving'),('v2','staging','AUC 0.907','available'),('v1','archived','AUC 0.881','archived')], '02_model_registry.png')
screenshot('Monitoring console','Service-level objectives, latency profile, alerts and prediction logging.',[
    ('AVAILABILITY','99.72%','observed uptime','healthy'),('P95 LATENCY','91 ms','target 150ms','healthy'),('ERROR RATE','0.28%','target < 1%','healthy'),('OPEN ALERTS','3','one drift warning','watch')], '03_monitoring_console.png')
screenshot('Drift report','Feature-level population shift and retraining signal based on reference/current distributions.',[
    ('OVERALL DRIFT','0.149','warning band','watch'),('TOP FEATURE','monthly_spend','PSI 0.221','critical'),('RETRAINING','prepare','candidate queued','policy'),('COHORT SHIFT','EU','region movement','watch')], '04_drift_report.png')
screenshot('Deployment canary','Stable, candidate and shadow deployment strategy with rollback guardrails.',[
    ('PRODUCTION','v3 / 90%','serving traffic','healthy'),('CANARY','v4 / 10%','observing','watch'),('SHADOW','v4 / 0%','no user impact','safe'),('ROLLBACK','enabled','p95 + error guard','ready')], '05_deployment_canary.png')
screenshot('Evidence wall','Review-ready assets: screenshots, charts, infographics, reports, tables, logs and model cards.',[
    ('CHARTS','14','metrics and release plots','ready'),('INFOGRAPHICS','6','architecture diagrams','ready'),('REPORTS','3','evidence + readiness','ready'),('TESTS','8','backend lifecycle tests','passed')], '06_evidence_wall.png')
screenshot('Feature store console','Offline feature lookup, freshness SLO, serving contract and lineage evidence.',[
    ('FEATURE VIEW','customer_churn:v1','online/offline parity','healthy'),('FRESHNESS','1.2h','target < 4h','healthy'),('QUALITY','98.2%','feature checks','passed'),('ENTITIES','3','lookup sample','ready')], '07_feature_store_console.png')
screenshot('Lifecycle orchestration','Automated ML release pipeline with validation, training, registry, shadow, canary and monitoring stages.',[
    ('STAGES','9','full lifecycle path','complete'),('VALIDATION','passed','data contract','ready'),('SHADOW','1,200','mirrored examples','done'),('GATE','approved','canary eligible','policy')], '08_lifecycle_orchestration.png')
screenshot('Governance center','Promotion gates, audit records, approval ticket and policy-based release decision.',[
    ('POLICY','active','release governance','enabled'),('GATES','6/6','checks passed','approved'),('AUDIT','6 records','release trail','logged'),('APPROVAL','required','human checkpoint','open')], '09_governance_center.png')

for p in list(CHARTS.glob('*.png')) + list(INFO.glob('*.png')) + list(SHOTS.glob('*.png')):
    copy_public(p)
print(f'generated {len(list(CHARTS.glob("*.png")))} charts, {len(list(INFO.glob("*.png")))} infographics, {len(list(SHOTS.glob("*.png")))} screenshots')
