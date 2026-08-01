from pathlib import Path

from supportgraph.models import DeterministicProvider, ModelRouter


def default_router() -> ModelRouter:
    root = Path(__file__).resolve().parents[2]
    return ModelRouter.from_yaml(
        root / "configs" / "models.example.yaml", {"local": DeterministicProvider()}
    )
