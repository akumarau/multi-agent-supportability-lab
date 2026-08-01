# Threat model

## Assets and trust boundaries

Assets include credentials, private repository content, issue-author personal data, model prompts, evaluation labels and report integrity. Untrusted input crosses boundaries at GitHub ingestion, issue bodies/comments, retrieved documentation, model responses and uploaded configuration.

## Principal threats and controls

| Threat | Example | Required control |
|---|---|---|
| Prompt injection | issue text asks an agent to reveal secrets or ignore policy | treat issue content as data; fixed system policy; allowlisted read-only tools |
| Secret exposure | logs contain tokens | rules-first redaction; minimal provider payloads; secret scanning |
| Excessive agency | generated recommendation closes an issue | no write tools; explicit human approval; least-privilege tokens |
| Hallucinated evidence | report invents a source | evidence IDs must resolve; critic rejects unsupported claims |
| Resource exhaustion | huge comments trigger high cost | schema size limits, pagination, call/time/cost budgets |
| Supply-chain compromise | malicious dependency or action | pin reviewed dependencies/actions, Dependabot, isolated builds |
| Data poisoning | adversarial public issues bias results | provenance, dataset snapshots, sampling review, anomaly checks |
| Cross-tenant leakage | cached retrieval mixes repositories | namespace stores and caches by repository/run |
| SSRF/path abuse | URLs or repository names reach internal systems | strict URL allowlists and no direct filesystem mapping |

## Residual risk

Public text may still contain personal or subsequently deleted information. Model providers may retain submitted content under their terms. Human reviewers can over-trust polished output. Therefore production use requires a privacy review, provider data-processing assessment, retention policy, audit log and clear advisory labelling.

## Abuse cases

Do not use the system to identify or rank individual reporters, infer sensitive traits, publish unverified security findings, or automate issue actions without accountable review. Security vulnerabilities discovered in public data should follow the affected project's disclosure process.
