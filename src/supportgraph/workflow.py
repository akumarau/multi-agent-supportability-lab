from __future__ import annotations

from time import perf_counter

from supportgraph.models import ModelRequest, ModelRouter
from supportgraph.schemas import (
    AgentResult,
    Evidence,
    GitHubIssue,
    Hypothesis,
    IssueCategory,
    ModelUsage,
    RecommendationAction,
    SupportReport,
)


def _call(router: ModelRouter, role: str, issue: GitHubIssue) -> tuple[dict, ModelUsage]:
    start = perf_counter()
    response = router.generate(role, ModelRequest(task=role, payload=issue.model_dump(mode="json")))
    usage = ModelUsage(
        role=role,
        provider=response.provider,
        model=response.model,
        duration_ms=(perf_counter() - start) * 1000,
        input_units=response.input_units,
        output_units=response.output_units,
    )
    return response.content, usage


def _facts(issue: GitHubIssue) -> list[Evidence]:
    evidence = [Evidence(id="issue-title", source=f"issue:{issue.number}", excerpt=issue.title)]
    if issue.body:
        evidence.append(
            Evidence(id="issue-body", source=f"issue:{issue.number}", excerpt=issue.body[:500])
        )
    return evidence


def _missing(issue: GitHubIssue) -> list[str]:
    text = f"{issue.title} {issue.body}".lower()
    checks = {"product version": "version", "reproduction steps": "steps", "diagnostic logs": "log"}
    return [label for label, token in checks.items() if token not in text]


def run_baseline(issue: GitHubIssue, router: ModelRouter) -> SupportReport:
    result, usage = _call(router, "baseline", issue)
    evidence = _facts(issue)
    return SupportReport(
        issue=issue,
        mode="single_model_baseline",
        category=IssueCategory(result["category"]),
        product_area="unclassified",
        missing_information=_missing(issue),
        evidence=evidence,
        hypotheses=[],
        agent_results=[],
        recommendation=RecommendationAction(result["recommendation"]),
        executive_summary=f"Issue #{issue.number}: {issue.title}",
        confidence=0.55,
        model_usage=[usage],
    )


class SupportabilityWorkflow:
    """Bounded, deterministic orchestration; agents never converse freely."""

    roles = ("intake", "duplicate", "investigator", "documentation", "critic", "reporter")

    def __init__(self, router: ModelRouter) -> None:
        self.router = router

    def run(self, issue: GitHubIssue) -> SupportReport:
        outputs: dict[str, dict] = {}
        usage: list[ModelUsage] = []
        results: list[AgentResult] = []
        evidence = _facts(issue)
        for role in self.roles:
            output, call_usage = _call(self.router, role, issue)
            outputs[role] = output
            usage.append(call_usage)
            results.append(
                AgentResult(
                    agent=role,
                    summary=f"{role} completed its bounded analysis.",
                    evidence_ids=[e.id for e in evidence],
                    confidence=0.65,
                )
            )
        intake = outputs["intake"]
        missing = _missing(issue)
        hypothesis = Hypothesis(
            statement="The report requires engineering validation.",
            evidence_ids=[e.id for e in evidence],
            confidence=0.45,
        )
        return SupportReport(
            issue=issue,
            mode="multi_agent_multi_model",
            category=IssueCategory(intake["category"]),
            product_area="unclassified",
            missing_information=missing,
            evidence=evidence,
            hypotheses=[hypothesis],
            agent_results=results,
            recommendation=RecommendationAction(outputs["critic"]["recommendation"]),
            executive_summary=(
                f"Analyse {issue.title!r}; collect {', '.join(missing) or 'no additional basics'}."
            ),
            confidence=0.65,
            model_usage=usage,
        )
