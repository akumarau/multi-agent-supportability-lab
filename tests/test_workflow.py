from supportgraph.factory import default_router
from supportgraph.schemas import GitHubIssue, IssueCategory
from supportgraph.workflow import SupportabilityWorkflow, run_baseline


def issue() -> GitHubIssue:
    return GitHubIssue(
        repository="public/repo",
        number=1,
        title="App crashes",
        body="Version 2. Steps included. Logs included.",
    )


def test_baseline_is_offline() -> None:
    report = run_baseline(issue(), default_router())
    assert report.category == IssueCategory.BUG
    assert len(report.model_usage) == 1


def test_workflow_has_bounded_specialists_and_citations() -> None:
    report = SupportabilityWorkflow(default_router()).run(issue())
    assert [result.agent for result in report.agent_results] == list(SupportabilityWorkflow.roles)
    assert len(report.model_usage) == 6
    assert report.hypotheses[0].evidence_ids
    assert report.requires_human_approval
