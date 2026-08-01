from fastapi import FastAPI

from supportgraph.factory import default_router
from supportgraph.schemas import GitHubIssue, SupportReport
from supportgraph.workflow import SupportabilityWorkflow, run_baseline

app = FastAPI(title="SupportGraph", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/analyze", response_model=SupportReport)
def analyze(issue: GitHubIssue, mode: str = "multi_agent") -> SupportReport:
    router = default_router()
    return (
        run_baseline(issue, router)
        if mode == "baseline"
        else SupportabilityWorkflow(router).run(issue)
    )
