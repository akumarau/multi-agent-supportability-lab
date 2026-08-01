from __future__ import annotations

import json
from abc import ABC, abstractmethod
from pathlib import Path

from supportgraph.schemas import GitHubIssue


class IssueSource(ABC):
    @abstractmethod
    def fetch(self, repository: str, numbers: list[int] | None = None) -> list[GitHubIssue]: ...


class JsonIssueSource(IssueSource):
    """Reads exported public issues without network access or credentials."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def fetch(self, repository: str, numbers: list[int] | None = None) -> list[GitHubIssue]:
        rows = json.loads(self.path.read_text(encoding="utf-8"))
        issues = [
            GitHubIssue.model_validate(row) for row in rows if row["repository"] == repository
        ]
        return issues if numbers is None else [issue for issue in issues if issue.number in numbers]


class GitHubApiIssueSource(IssueSource):
    """Extension point for authenticated REST/GraphQL ingestion."""

    def fetch(self, repository: str, numbers: list[int] | None = None) -> list[GitHubIssue]:
        raise NotImplementedError(
            "Live GitHub ingestion is intentionally not enabled in the offline MVP"
        )
