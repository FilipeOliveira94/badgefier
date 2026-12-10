# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
# Domains follow the DP-750 study guide (skills measured as of March 11, 2026):
# 1 Set up and configure an Azure Databricks environment (15-20%)
# 2 Secure and govern Unity Catalog objects (15-20%)
# 3 Prepare and process data (30-35%)
# 4 Deploy and maintain data pipelines and workloads (30-35%)
TOPICS = {
 'compute': 'Compute selection, configuration, libraries and permissions',
 'objects': 'Unity Catalog objects, DDL, foreign catalogs and Genie',
 'access': 'Privileges, row filters, column masks and ABAC',
 'identity': 'Key Vault secrets, service principals and managed identities',
 'govern': 'Comments, retention, lineage, audit and Delta Sharing',
 'model': 'Ingestion design, formats, layout and SCD modeling',
 'ingest': 'Lakeflow Connect, notebooks, SQL, CDC, streaming and Event Hubs',
 'xform': 'Profiling, cleansing, reshaping and loading data',
 'quality': 'Constraints, schema enforcement and expectations',
 'pipe': 'Pipeline design, notebooks vs declarative pipelines, error handling',
 'jobs': 'Lakeflow Jobs: triggers, schedules, alerts and restarts',
 'devops': 'Git, testing strategy and bundle deployment',
 'monitor': 'Cost, troubleshooting, Delta maintenance and Azure Monitor',
}
DOMAIN = {'compute': 1, 'objects': 1, 'access': 2, 'identity': 2, 'govern': 2,
          'model': 3, 'ingest': 3, 'xform': 3, 'quality': 3,
          'pipe': 4, 'jobs': 4, 'devops': 4, 'monitor': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
