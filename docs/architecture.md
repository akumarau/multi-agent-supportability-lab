# Architecture

## Design goals

SupportGraph prioritises reproducibility, bounded execution, evidence traceability and replaceable providers. It explicitly separates orchestration from generation so experiments can change a model assignment without changing workflow code.

## Components

1. **Ingestion** converts an external record into `GitHubIssue`. `JsonIssueSource` is offline and `GitHubApiIssueSource` marks the future live boundary.
2. **Schemas** enforce size limits, enums, confidence bounds and explicit evidence identifiers.
3. **Router** maps each role to a named provider and model via YAML. Providers implement one structured-generation contract.
4. **Workflow** invokes six roles in a fixed order. It has no recursive handoffs or free-form agent conversation.
5. **Baseline** makes one model call against the same issue schema for an honest comparison.
6. **Surfaces** expose the same workflow through FastAPI, Streamlit and the evaluation CLI.
7. **Evaluation** compares reports against labels and records quality metrics independently of providers.

## State and evidence

Reports carry source excerpts, evidence-linked hypotheses, per-role results and model-usage records. Evidence identifiers are local references; future ingestion must add immutable source URLs and content hashes. Unsupported hypotheses should be rejected by the critic before the approval gate.

## Determinism and stopping conditions

The workflow has exactly six calls and returns once all roles finish. Production providers should add per-call timeouts, bounded retries and a total cost budget. Workflow configuration records the intended maximum; a future supervisor will enforce it at runtime.

## Extension points

- Add provider adapters without importing provider SDKs into workflow code.
- Replace the duplicate placeholder with embeddings plus a narrowed judge step.
- Add read-only repository/document retrieval returning `Evidence` objects.
- Persist immutable run manifests, prompts, configuration hashes and usage.
- Add human approval before any external issue mutation.

## Deliberate non-goals for v0.1

No autonomous GitHub writes, agent-to-agent chat, production root-cause diagnosis, vector database, authentication system, or claims of model-quality improvement are included.
