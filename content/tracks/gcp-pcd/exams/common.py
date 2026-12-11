# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'arch': 'Platform choice, regions, failover, affinity, caching and cost',
 'api': 'REST and gRPC APIs, API Gateway and Apigee',
 'async': 'Pub/Sub, Eventarc, Cloud Tasks, Workflows and Cloud Scheduler',
 'sec': 'Retention, vulnerability scanning, secrets, keys and Binary Authorization',
 'authn': 'ADC, service identities, service-to-service auth and private networking',
 'store': 'Choosing stores, key design, consistency, signed URLs and BigQuery writes',
 'env': 'Local emulators, developer tools and AI assistance',
 'build': 'Cloud Build, buildpacks, Artifact Registry, provenance and Cloud Deploy',
 'test': 'Unit and integration testing in the pipeline',
 'run': 'Deploying to Cloud Run: source, revisions, traffic, triggers and probes',
 'gke': 'Deploying to GKE: Deployments, Services, probes and HPA',
 'integ': 'Connecting to databases, storage and messaging from code',
 'apis': 'Calling Google Cloud APIs: libraries, paging, batching and retries',
 'obs': 'Logs, metrics, traces, Error Reporting and troubleshooting',
}
DOMAIN = {'arch': 1, 'api': 1, 'async': 1, 'sec': 1, 'authn': 1, 'store': 1,
          'env': 2, 'build': 2, 'test': 2,
          'run': 3, 'gke': 3,
          'integ': 4, 'apis': 4, 'obs': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
