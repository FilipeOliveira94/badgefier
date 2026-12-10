# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'agents': 'Agent architecture, orchestration, state and context',
 'reliab': 'Reliability, scale, MCP and retrieval grounding',
 'obs': 'Telemetry, monitoring and tracing',
 'incident': 'Failure diagnosis and incident response',
 'evals': 'Evaluation systems and LLM-as-judge',
 'cost': 'Cost and latency optimization',
 'guard': 'Runtime guardrails, threat defense, identity and audit',
 'fleet': 'Agent fleets for software delivery (Claude Code)',
}
DOMAIN = {'agents': 1, 'reliab': 2, 'obs': 3, 'incident': 4, 'evals': 5, 'cost': 6, 'guard': 7, 'fleet': 8}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
