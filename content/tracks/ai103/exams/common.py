# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'plan': 'Choosing models, Foundry services, retrieval and memory',
 'setup': 'Foundry projects, deployments, app connections and CI/CD',
 'ops': 'Quotas, rate limits, monitoring and security',
 'rai': 'Guardrails, safety evaluation, auditing and agent governance',
 'gen': 'Generative apps: Responses API, RAG, SDKs and evaluation',
 'agent': 'Foundry agents: tools, MCP, function calling and memory',
 'multi': 'Multi-agent orchestration, workflows and approvals',
 'tune': 'Prompting, parameters, reasoning, reflection and routing',
 'vgen': 'Image and video generation and editing',
 'vision': 'Multimodal image and video understanding',
 'text': 'Text analysis, structured extraction and translation',
 'speech': 'Speech recognition, synthesis, translation and voice agents',
 'search': 'Indexing, enrichment and retrieval pipelines',
 'docx': 'Document extraction with Content Understanding and Document Intelligence',
}
DOMAIN = {'plan': 1, 'setup': 1, 'ops': 1, 'rai': 1,
          'gen': 2, 'agent': 2, 'multi': 2, 'tune': 2,
          'vgen': 3, 'vision': 3, 'text': 4, 'speech': 4, 'search': 5, 'docx': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
