# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'ai': 'AI and ML concepts, learning and data types, inference',
 'usecase': 'AI use cases and AWS AI services',
 'mlops': 'ML lifecycle, MLOps, metrics and SageMaker AI',
 'gen': 'Generative AI concepts, FM lifecycle and token pricing',
 'agentic': 'Agentic AI, MCP and multi-agent patterns',
 'genbiz': 'Generative AI strengths, limits, selection and business value',
 'awsgen': 'AWS generative AI services and cost tradeoffs',
 'fmapp': 'FM selection, inference parameters, RAG and agents',
 'prompt': 'Prompt engineering techniques and risks',
 'tune': 'Training and fine-tuning foundation models',
 'eval': 'Evaluating foundation models and FM applications',
 'rai': 'Responsible AI, bias and Bedrock Guardrails',
 'explain': 'Transparency, explainability and Model Cards',
 'sec': 'Securing AI systems',
 'gov': 'Governance and compliance for AI',
}
DOMAIN = {'ai': 1, 'usecase': 1, 'mlops': 1, 'gen': 2, 'agentic': 2, 'genbiz': 2, 'awsgen': 2,
          'fmapp': 3, 'prompt': 3, 'tune': 3, 'eval': 3, 'rai': 4, 'explain': 4, 'sec': 5, 'gov': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
