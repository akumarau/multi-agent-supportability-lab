from pathlib import Path

from supportgraph.models import DeterministicProvider, ModelRequest, ModelRouter


def test_provider_is_deterministic() -> None:
    provider = DeterministicProvider()
    request = ModelRequest(task="intake", payload={"title": "Crash on launch"})
    assert provider.generate(request) == provider.generate(request)


def test_router_loads_config() -> None:
    root = Path(__file__).resolve().parents[1]
    router = ModelRouter.from_yaml(
        root / "configs/models.example.yaml", {"local": DeterministicProvider()}
    )
    response = router.generate(
        "intake", ModelRequest(task="intake", payload={"title": "Docs guide"})
    )
    assert response.model == "fast-structured-placeholder"
