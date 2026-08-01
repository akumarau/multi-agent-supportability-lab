# Model routing

Routing is task-driven and stored in `configs/models.example.yaml`.

| Role | Desired capability | Rationale |
|---|---|---|
| Intake | inexpensive structured extraction | high volume, constrained task |
| Duplicate | embedding shortlist plus small judge | avoid all-pairs generation |
| Investigator | strong evidence synthesis | competing hypotheses require reasoning |
| Documentation | retrieval and instruction following | locate and assess guidance |
| Critic | independent provider/model family | reduce correlated failure modes |
| Reporter | clear constrained writing | communicate validated state only |

The example routes all roles to an offline provider while retaining different model identifiers. This demonstrates configuration, not real model diversity. Production runs must record the resolved provider/model, routing reason, parameters, latency and usage. Fallbacks should never silently lower assurance: expose them in the report and require review.
