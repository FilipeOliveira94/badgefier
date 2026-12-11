# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'access': 'Workspace, item, row, column, object and file access',
 'gov': 'Sensitivity labels and endorsement',
 'alm': 'Version control, .pbip and deployment pipelines',
 'reuse': 'Impact analysis, XMLA endpoint and reusable assets',
 'get': 'Connections, discovery, OneLake integration and store choice',
 'xf': 'Views, star schema, joins, cleansing and type conversion',
 'query': 'Querying with the visual editor, SQL, KQL and DAX',
 'model': 'Storage modes, relationships, composite and large models',
 'dax': 'DAX calculations, calculation groups and field parameters',
 'perf': 'Report, DAX and refresh performance; incremental refresh',
 'dl': 'Direct Lake: OneLake vs SQL, framing and fallback',
}
DOMAIN = {'access': 1, 'gov': 1, 'alm': 1, 'reuse': 1, 'get': 2, 'xf': 2, 'query': 2,
          'model': 3, 'dax': 3, 'perf': 3, 'dl': 3}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
