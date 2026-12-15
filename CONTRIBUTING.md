# Contributing

Thank you for helping improve MASTER BRAIN AI.

## Before opening an issue

- Search existing issues and documentation.
- Describe the problem or research question.
- Include minimal reproducible steps, expected and actual behaviour, and environment details.
- For research proposals, include related work and a falsifiable hypothesis where possible.

## Development setup

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
python -m pytest
```

## Pull requests

- Keep changes focused and explain the rationale.
- Add or update tests for behaviour changes.
- Update documentation and limitations.
- Do not commit credentials, private data, medical records, or large unlicensed datasets.
- Do not present simulated outputs as experimental findings.

## Code quality

Prefer readable, typed, dependency-light Python. Tests should be deterministic and should not require network access.
