# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'plat': 'Platform components, Lakebase and Marketplace',
 'objects': 'Catalog objects, views and metric views',
 'discover': 'Certified data, tags and lineage',
 'clean': 'Cleaning Unity Catalog tables with SQL',
 'import': 'Importing data: upload, files, connectors, sharing',
 'wh': 'SQL warehouses and Genie Code',
 'query': 'Joins, set operators, filters and aggregates',
 'tables': 'Tables, materialized views, federation and time travel',
 'perf': 'Photon, query history, profiles and caching',
 'layout': 'Delta history, layout optimization and fixing queries',
 'dash': 'Dashboards, visualizations and parameters',
 'share': 'Sharing, schedules, embedding and alerts',
 'genie': 'Genie Agents: build, share and tune',
 'model': 'Star, snowflake, data vault and medallion',
 'sec': 'Namespace, privileges, ownership and PII',
}
DOMAIN = {'plat': 1, 'objects': 1, 'discover': 2, 'clean': 2, 'import': 3, 'wh': 4, 'query': 4, 'tables': 4,
          'perf': 5, 'layout': 5, 'dash': 6, 'share': 6, 'genie': 7, 'model': 8, 'sec': 9}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
