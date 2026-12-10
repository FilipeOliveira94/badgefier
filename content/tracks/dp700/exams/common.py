# kinds: 's' single, 'm2' choose two, 'm3' choose three, 'yn' yes/no per statement
TOPICS = {
 'ws':'Workspace settings (Spark, domains, OneLake, environments)',
 'alm':'Lifecycle: Git, deployment pipelines, database projects',
 'sec':'Security & governance (access, RLS/CLS/DDM, labels, endorsement)',
 'orch':'Orchestration (pipelines vs notebooks, triggers, parameters, expressions)',
 'load':'Loading patterns (full/incremental, dimensional, SCD)',
 'batch':'Batch ingestion (store choice, shortcuts, mirroring, pipelines, dataflows)',
 'xf':'Transformation (PySpark, T-SQL, KQL, dedup, nulls, late data)',
 'stream':'Streaming (eventstreams, structured streaming, KQL, windows)',
 'mon':'Monitoring & alerts',
 'err':'Identify and resolve errors',
 'opt':'Performance optimization',
}
DOMAIN = {'ws':1,'alm':1,'sec':1,'orch':1,'load':2,'batch':2,'xf':2,'stream':2,'mon':3,'err':3,'opt':3}
def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page (vendor docs or official outline) the question is written from.
    Required unless the exam file sets a SOURCE fallback; must be on an allowed domain (content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option (per statement for yn), in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
