# Research and Engineering Roadmap

This roadmap is a living plan. Milestones may change when evidence, feasibility, or safety considerations warrant it.

## Phase 0 — Reproducible foundations (current)

- Python package structure, tests, CI, documentation.
- Transparent baseline memory store and retrieval function.
- Explicit separation between implementation facts and neuroscience-inspired hypotheses.

**Exit criteria:** tests pass on supported Python versions; installation and demo work from a clean environment; design limitations are documented.

## Phase 1 — Evaluation before complexity

- Define retrieval tasks and a small, versioned benchmark.
- Compare keyword overlap with simple baselines (recency-only, importance-only, and random retrieval).
- Pre-register metrics such as Precision@k, Recall@k, and mean reciprocal rank where appropriate.
- Perform ablations; report error categories and confidence intervals where sample size supports them.

**Exit criteria:** reproducible evaluation script, dataset card, baseline report, and limitations.

## Phase 2 — Learning-based retrieval

- Investigate sparse retrieval and embedding-based semantic search.
- Evaluate memory consolidation and forgetting policies as computational mechanisms.
- Compare accuracy, latency, memory use, and robustness.
- Avoid implying that an algorithm reproduces biological memory.

## Phase 3 — Neuroscience-informed hypotheses

- Review memory systems, working memory, episodic memory, consolidation, and forgetting.
- Translate selected findings into explicit computational hypotheses.
- Use public datasets only when terms, provenance, and ethical constraints permit.
- Keep computational results distinct from human or animal experimental findings.

## Phase 4 — Multi-scale research prototypes

Potential topics, subject to literature review and feasibility:
- Continual and lifelong learning
- Causal representation and world models
- Adaptive memory systems
- Neuro-symbolic and bio-inspired computation
- Computational neuroscience and dynamical systems
- Neurogenomics and biological digital-twin concepts

## Phase 5 — Independent validation and translation

- External code review and replication.
- Expert collaboration and formal research supervision.
- Safety, privacy, governance, and regulatory analysis.
- Product discovery only after technical evidence and user need are established.

## Long-horizon tracks

- ANI: bounded task-specific systems.
- AGI: generality as a research question; no capability claim is made.
- ASI: artificial superintelligence as a speculative, safety-critical research topic.
- SI: programme-specific “Super Intelligence” track; terminology is not standardized and may overlap with ASI in external literature.
- Intelligence Architecture Invention Lab: investigate architectures outside current taxonomies.

## Progress reporting

Every milestone should record: question, prior art, hypothesis, method, code revision, environment, dataset provenance, metrics, results, failures, limitations, and next decision.
