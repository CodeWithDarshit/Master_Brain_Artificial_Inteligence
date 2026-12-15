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
- [ ] Literature review and formal research question for the next milestone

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

- `docs/` — research charter, architecture, roadmap, integrity and validation policy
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
