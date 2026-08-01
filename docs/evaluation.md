# Evaluation

## Question and hypotheses

The primary question is whether specialisation and model diversity improve report quality relative to a single structured call. Pre-register the expected direction for category accuracy, recommendation agreement, evidence coverage, unsupported-claim rate, cost and latency before running hosted models.

## Modes

1. Single model and one prompt (included).
2. Single tool-enabled agent (planned).
3. Specialised agents with one model (configuration variant).
4. Specialised agents with routed models (included as a routing scaffold).
5. Multi-model workflow without critic (planned ablation).
6. Full workflow with critic and human approval.

## Dataset

The checked-in three-record dataset is synthetic and tests mechanics only. A meaningful benchmark should contain at least 100 public issues, sampled before labels are reviewed, with repository, time window and exclusion rules recorded. Two reviewers should independently label category, duplicate relationship, missing evidence, documentation gap, priority and disposition; disagreements require adjudication. Preserve issue URLs and snapshot dates while respecting deleted or redacted content.

Never treat repository labels as perfect ground truth. They can seed review but may encode inconsistent triage practices.

## Metrics

- Classification: per-class precision, recall, macro F1 and confusion matrix
- Duplicate detection: pair precision/recall and cluster purity
- Recommendation: human-disposition agreement
- Evidence: supported-claim coverage and unsupported-claim rate
- Root cause/usefulness: blinded reviewer score with inter-rater agreement
- Efficiency: median/p95 latency, tokens and estimated cost per issue
- Stability: agreement across repeated runs with fixed inputs

The MVP CLI computes category accuracy, recommendation accuracy and hypothesis evidence coverage. Accuracy is intentionally not labelled F1.

## Experimental controls

Pin dataset snapshot, prompts, provider versions, temperatures, routing config and code revision. Randomise review order and hide architecture labels from reviewers. Repeat stochastic modes, publish confidence intervals, report failures and analyse cost-quality trade-offs. Do not tune prompts on the test split.

## Interpreting results

A richer workflow is only better if improvements survive uncertainty and justify added latency, cost and operational risk. The deterministic provider validates plumbing; its scores are not evidence about language-model capability.
