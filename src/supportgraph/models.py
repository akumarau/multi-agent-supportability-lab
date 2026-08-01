from __future__ import annotations

import json
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel


class ModelRequest(BaseModel):
    task: str
    system: str = ""
    payload: dict[str, Any]


class ModelResponse(BaseModel):
    content: dict[str, Any]
    provider: str
    model: str
    input_units: int = 0
    output_units: int = 0


class ModelProvider(ABC):
    """Provider-independent structured generation contract."""

    @abstractmethod
    def generate(self, request: ModelRequest) -> ModelResponse: ...


class DeterministicProvider(ModelProvider):
    """Offline reference provider used by examples and tests."""

    def generate(self, request: ModelRequest) -> ModelResponse:
        text = json.dumps(request.payload).lower()
        if any(word in text for word in ("crash", "failure", "broken", "error")):
            category, recommendation = "bug", "investigate"
        elif any(word in text for word in ("docs", "documentation", "guide")):
            category, recommendation = "documentation_gap", "document"
        elif any(word in text for word in ("setting", "configure", "configuration")):
            category, recommendation = "configuration", "request_evidence"
        elif any(word in text for word in ("feature", "request", "add support")):
            category, recommendation = "feature_request", "route_elsewhere"
        else:
            category, recommendation = "unknown", "request_evidence"
        content = {"category": category, "recommendation": recommendation}
        return ModelResponse(
            content=content,
            provider="local",
            model="deterministic-v1",
            input_units=len(text.split()),
            output_units=len(json.dumps(content).split()),
        )


@dataclass(frozen=True)
class Route:
    role: str
    provider: str
    model: str


class ModelRouter:
    def __init__(self, routes: dict[str, Route], providers: dict[str, ModelProvider]) -> None:
        self.routes = routes
        self.providers = providers

    @classmethod
    def from_yaml(cls, path: Path, providers: dict[str, ModelProvider]) -> ModelRouter:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        routes = {
            role: Route(role, cfg["provider"], cfg["model"]) for role, cfg in raw["routes"].items()
        }
        return cls(routes, providers)

    def generate(self, role: str, request: ModelRequest) -> ModelResponse:
        route = self.routes[role]
        response = self.providers[route.provider].generate(request)
        return response.model_copy(update={"provider": route.provider, "model": route.model})
