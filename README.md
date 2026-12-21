# Multi-Agent Supportability Lab

**SupportGraph** is an offline-first experiment for turning public GitHub issues into evidence-backed engineering supportability briefs. It compares a single-model baseline with a bounded, specialised multi-agent workflow and makes model routing explicit rather than decorative.

Background article: [Supportability Is Not Just a Cost Centre](https://www.linkedin.com/pulse/supportability-just-cost-centre-anupam-kumar-updpe/).
New articles arrive monthly in [The Evidence Ledger](https://www.linkedin.com/newsletters/7536721100077158400/), my LinkedIn newsletter.

> Status: foundation release. Agent boundaries, evaluation hooks, API and UI are functional; hosted providers, semantic duplicate search, retrieval and a human-labelled benchmark are planned extensions.

## Why this repository exists

The research question is: **does specialised multi-agent, multi-model orchestration improve accuracy, evidence coverage and usefulness enough to justify its cost and complexity?**

The project is designed for reproducible comparisons. Basic tests and demos use a deterministic local provider, require no network access, and consume no API keys. Public-looking sample records are synthetic examples—not copied private reports or claims about real issue outcomes.

## What is included

- Provider-independent `ModelProvider` interface and YAML routing
- Single-call baseline and controlled six-stage workflow
- Placeholder intake, duplicate, investigation, documentation, critic and reporting roles
- Typed Pydantic inputs, outputs, evidence, hypotheses and usage records
- JSON-file issue source plus a live GitHub source extension point
- FastAPI endpoint, Streamlit demo and evaluation CLI
- Public synthetic sample data, unit/API/evaluation tests, Docker and GitHub Actions
- Architecture, evaluation, routing, security and threat-model documentation

## Quick start

Requires Python 3.12+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
uvicorn supportgraph.api:app --reload
```

Open `http://localhost:8000/docs`, or start the demo:

```bash
streamlit run app/streamlit_app.py
```

Run the comparison scaffold:

```bash
supportgraph-eval --mode baseline
supportgraph-eval --mode multi_agent
```

Docker users can run `docker compose up --build` to expose the API on port 8000 and demo on 8501.

## Workflow

```text
public issue -> intake -> duplicate -> investigation -> documentation -> critic -> reporter
       |                                                                  |
       +---------------- typed evidence and bounded state -----------------+
                                                                          v
                                                                  human approval
```

Every step has a typed result and the supervisor executes a fixed number of model calls. The critic does not publish changes, and reports retain a human-approval flag.

## API example

```bash
curl -X POST 'http://localhost:8000/analyze?mode=baseline' \
  -H 'content-type: application/json' \
  -d '{"repository":"public/repo","number":1,"title":"App crashes","body":"Version 1.0; steps and logs included."}'
```

## Repository map

```text
app/                     Streamlit demonstration
configs/                 model, workflow and evaluation settings
data/                    synthetic public-safe samples and labels
docs/                    design, evaluation and security rationale
src/supportgraph/        schemas, providers, ingestion, workflow, API
tests/                   offline test suite
.github/workflows/       CI and container validation
```

## Model providers

The included deterministic provider is deliberately simple: it proves orchestration and evaluation without pretending to perform production-quality reasoning. To integrate a hosted or local model, implement `ModelProvider.generate`, register it in the router, and change `configs/models.example.yaml`. Keep secrets outside version control and validate structured output before use.

## Scope and limitations

This release does not fetch live GitHub data, calculate embeddings, diagnose real root causes, call multiple commercial model families, or automatically act on issues. The three sample issues are synthetic and are only sufficient to exercise the harness. See [evaluation](docs/evaluation.md) for the benchmark plan and [architecture](docs/architecture.md) for extension seams.

## Contributing and safety

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [the threat model](docs/threat-model.md). Never submit confidential issue data, credentials or unsanitised logs. Model output is advisory and requires human review.

## Follow the work

- **Read the article:** [Supportability Is Not Just a Cost Centre](https://www.linkedin.com/pulse/supportability-just-cost-centre-anupam-kumar-updpe/)
- **Get the next one:** [The Evidence Ledger](https://www.linkedin.com/newsletters/7536721100077158400/), my monthly LinkedIn newsletter. Each edition links the code behind it.
- **Useful?** Star this repo, or [follow me on GitHub](https://github.com/akumarau).
- **Questions or corrections:** [open an issue](https://github.com/akumarau/multi-agent-supportability-lab/issues/new).

## License

MIT
