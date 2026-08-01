# Contributing

Contributions should preserve offline tests, typed boundaries and human approval. Use public, redistributable or synthetic fixtures only; remove secrets, personal data and private logs.

1. Create a focused branch.
2. Install `pip install -e '.[dev]'`.
3. Run `ruff check .` and `pytest`.
4. Add tests and documentation for behavioural changes.
5. Explain provider costs, data handling and evaluation impact in the pull request.

Provider adapters must implement the existing interface, validate output, define timeouts and avoid logging credentials or full issue bodies. New agents require a bounded role, typed result and measurable reason for existing.
