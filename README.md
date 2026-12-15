# MASTER BRAIN AI

**Research • Engineering • Invention • Open Science**

MASTER BRAIN AI is an independent, evidence-driven research and engineering programme exploring brain-inspired computational intelligence. Its first public milestone is a reproducible software baseline for memory and retrieval. The long-term programme connects machine learning, neuroscience, cognitive science, computational biology, mathematics, and responsible AI.

> **Research integrity:** this repository distinguishes hypotheses, conceptual proposals, simulations, software demonstrations, and experimentally validated findings. No result is described as biological validation unless a real, appropriately reviewed experiment supports it.

## Current status

- [x] Repository charter and research-integrity policy
- [x] Initial research roadmap and architecture notes
- [x] First runnable software prototype: transparent, keyword-based memory retrieval
- [x] Unit tests and continuous-integration workflow
- [ ] Empirical benchmark against clearly defined baselines
- [ ] Public-dataset study with documented permissions and limitations
- [x] Lecture 001 foundation lesson and research notebook\n- [x] Lecture 002 Part 1: mathematical foundations, Python practical, and unit tests\n- [x] Lecture 002 Part 2: probability, uncertainty, and information theory\n- [ ] Empirical benchmark against clearly defined baselines

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
python examples/basic_memory_demo.py
```

No GPU, private dataset, or external API key is required for this baseline.

## Repository map

- `docs/` — research charter, architecture, roadmap, integrity and validation policy\n- `LECTURES/` — sequential course materials, research notebooks, and lesson indexes\n- `GLOBAL_RESEARCH_RADAR/` — dated reviews of relevant external research
- `src/master_brain_ai/` — installable Python package
- `tests/` — deterministic unit tests
- `examples/` — runnable demonstrations
- `.github/workflows/` — automated test workflow

## Research principles

1. Start with a falsifiable question, not a claim of novelty.
2. Review prior work before describing an idea as new.
3. Define baselines, metrics, datasets, and failure cases before experiments.
4. Make experiments reproducible; record versions, seeds, and configurations.
5. Report negative results and limitations.
6. Protect human and biological data; obtain appropriate ethics and biosafety review before any real-world study.
7. Treat brain-inspired analogies as hypotheses, not proof of biological equivalence.

## Programme tracks

ANI, AGI, ASI, and the programme-specific SI research track are long-term conceptual tracks, not capabilities claimed by this repository. The **Intelligence Architecture Invention Lab** explores alternative architectures. Progress is evaluated through concrete, bounded milestones rather than promises of achieving general or superintelligent systems.

## Contributing and contact

The project is currently maintained as an independent learning and research portfolio. Issues should include a clear problem statement, expected behaviour, evidence, and reproducible steps. See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/RESEARCH_INTEGRITY.md](docs/RESEARCH_INTEGRITY.md).

## Global research and contribution ecosystem

The project maintains dedicated systems for international research discovery, owner-supplied contributions, technical discussions, design decisions, and standards:

- [Global Research Radar](GLOBAL_RESEARCH_RADAR/README.md) — review new papers, datasets, tools, benchmarks, standards, and technologies using a source-first workflow.
- [User Contributions](USER_CONTRIBUTIONS/README.md) — submit code, notebooks, algorithms, ideas, and experiments for review and integration.
- [Research Discussions](DISCUSSIONS/README.md) — structured technical debate and research discussion records.
- [Decision Records](DECISIONS/README.md) — preserve the rationale behind architecture and research decisions.
- [Research Domains](RESEARCH_DOMAINS/README.md) — living map of relevant scientific and engineering disciplines.
- [Standards and Governance](STANDARDS_AND_GOVERNANCE/README.md) — quality, safety, privacy, reproducibility, and relevant international frameworks.

All repository content, code comments, technical documents, research records, and contribution templates are maintained in professional English for an international technical audience. Learning discussions may be conducted in Hindi, with technical terms explained in English.

New developments are not adopted merely because they are recent or popular. They are screened for primary-source evidence, prior art, reproducibility, relevance, licensing, safety, and measurable value.
