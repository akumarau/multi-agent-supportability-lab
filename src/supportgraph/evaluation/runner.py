from __future__ import annotations

import argparse
import json
from pathlib import Path

from supportgraph.factory import default_router
from supportgraph.schemas import EvaluationLabel, EvaluationMetrics, GitHubIssue, SupportReport
from supportgraph.workflow import SupportabilityWorkflow, run_baseline


def evaluate(reports: list[SupportReport], labels: list[EvaluationLabel]) -> EvaluationMetrics:
    truth = {label.issue_number: label for label in labels}
    matched = [
        (report, truth[report.issue.number]) for report in reports if report.issue.number in truth
    ]
    count = len(matched)
    if not count:
        return EvaluationMetrics(
            examples=0, category_accuracy=0, recommendation_accuracy=0, evidence_coverage=0
        )
    supported = sum(bool(h.evidence_ids) for report, _ in matched for h in report.hypotheses)
    claims = sum(len(report.hypotheses) for report, _ in matched)
    return EvaluationMetrics(
        examples=count,
        category_accuracy=sum(report.category == label.category for report, label in matched)
        / count,
        recommendation_accuracy=sum(
            report.recommendation == label.recommendation for report, label in matched
        )
        / count,
        evidence_coverage=supported / claims if claims else 1.0,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("baseline", "multi_agent"), default="multi_agent")
    parser.add_argument("--data", type=Path, default=Path("data/samples/issues.json"))
    parser.add_argument("--labels", type=Path, default=Path("data/evaluation/labels.json"))
    args = parser.parse_args()
    issues = [GitHubIssue.model_validate(x) for x in json.loads(args.data.read_text())]
    labels = [EvaluationLabel.model_validate(x) for x in json.loads(args.labels.read_text())]
    router = default_router()
    reports = [
        run_baseline(i, router)
        if args.mode == "baseline"
        else SupportabilityWorkflow(router).run(i)
        for i in issues
    ]
    print(evaluate(reports, labels).model_dump_json(indent=2))


if __name__ == "__main__":
    main()
