from supportgraph.evaluation.runner import evaluate
from supportgraph.factory import default_router
from supportgraph.schemas import EvaluationLabel, GitHubIssue, IssueCategory, RecommendationAction
from supportgraph.workflow import run_baseline


def test_evaluation_metrics() -> None:
    issue = GitHubIssue(repository="public/repo", number=1, title="Crash error")
    report = run_baseline(issue, default_router())
    label = EvaluationLabel(
        issue_number=1, category=IssueCategory.BUG, recommendation=RecommendationAction.INVESTIGATE
    )
    metrics = evaluate([report], [label])
    assert metrics.category_accuracy == 1
    assert metrics.recommendation_accuracy == 1
