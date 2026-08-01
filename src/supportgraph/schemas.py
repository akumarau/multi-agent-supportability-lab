from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field, HttpUrl


class IssueCategory(StrEnum):
    BUG = "bug"
    DOCUMENTATION = "documentation_gap"
    CONFIGURATION = "configuration"
    FEATURE = "feature_request"
    EXTERNAL = "external_dependency"
    UNKNOWN = "unknown"


class RecommendationAction(StrEnum):
    FIX = "fix"
    INVESTIGATE = "investigate"
    DOCUMENT = "document"
    REQUEST_EVIDENCE = "request_evidence"
    CLOSE_DUPLICATE = "close_duplicate"
    ROUTE = "route_elsewhere"


class GitHubIssue(BaseModel):
    repository: str
    number: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=500)
    body: str = Field(default="", max_length=100_000)
    labels: list[str] = Field(default_factory=list)
    comments: list[str] = Field(default_factory=list)
    url: HttpUrl | None = None
    created_at: datetime | None = None


class Evidence(BaseModel):
    id: str
    source: str
    excerpt: str


class Hypothesis(BaseModel):
    statement: str
    evidence_ids: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)


class AgentResult(BaseModel):
    agent: str
    summary: str
    evidence_ids: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)


class ModelUsage(BaseModel):
    role: str
    provider: str
    model: str
    duration_ms: float = Field(ge=0)
    input_units: int = Field(ge=0)
    output_units: int = Field(ge=0)


class SupportReport(BaseModel):
    issue: GitHubIssue
    mode: str
    category: IssueCategory
    product_area: str
    missing_information: list[str]
    evidence: list[Evidence]
    hypotheses: list[Hypothesis]
    agent_results: list[AgentResult]
    recommendation: RecommendationAction
    executive_summary: str
    confidence: float = Field(ge=0, le=1)
    requires_human_approval: bool = True
    model_usage: list[ModelUsage] = Field(default_factory=list)


class EvaluationLabel(BaseModel):
    issue_number: int
    category: IssueCategory
    recommendation: RecommendationAction


class EvaluationMetrics(BaseModel):
    examples: int
    category_accuracy: float
    recommendation_accuracy: float
    evidence_coverage: float
