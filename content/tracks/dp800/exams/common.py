# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'tables': 'Tables, specialized tables, JSON columns, constraints, sequences and partitioning',
 'prog': 'Views, functions, stored procedures and triggers',
 'tsql': 'CTEs, window, JSON, regex and fuzzy functions, graph queries and error handling',
 'aitools': 'GitHub Copilot, Copilot in Fabric and MCP',
 'sec': 'Encryption, masking, row-level security, permissions and auditing',
 'perf': 'Configuration, isolation levels, plans, Query Store and blocking',
 'cicd': 'CI/CD with SQL database projects',
 'integ': 'Data API builder, Azure Monitor and change handling',
 'models': 'External models, chunking and embeddings',
 'search': 'Full-text, vector and hybrid search',
 'rag': 'Retrieval-augmented generation in T-SQL',
}
DOMAIN = {'tables': 1, 'prog': 1, 'tsql': 1, 'aitools': 1, 'sec': 2, 'perf': 2, 'cicd': 2, 'integ': 2,
          'models': 3, 'search': 3, 'rag': 3}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
