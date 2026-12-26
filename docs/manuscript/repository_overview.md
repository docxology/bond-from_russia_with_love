# LURES — repository overview (resolved source summary)

`bond-from_russia_with_love` is the PROJECT BOND film package for *From Russia
with Love* (1963), codename **LURES**. It models the film's deception operation
as deterministic mission software implementing the frozen `bond_api`
`MissionProvider` surface.

## Scope

The domain modules cover the entrapment deception engine, logistic lure-bite
profiles with exact 0/1 knapsack bait allocation, layered-XOR SIGINT capture
and noisy-radio intercepts, four-site TDOA Gauss-Newton emitter geolocation,
courier rendezvous scheduling (EDF vs exact subset DP), and the challenge/
response defector handoff state machine. `mission.py` composes them into a
`MissionOutcome` with provenance and debrief for the package provider.

## Verification

CI runs locked dependency sync, Ruff lint/format, mypy, the pytest suite with a
90% coverage floor, the preflight script, and a template-leftover guard:

```bash
uv sync --extra dev
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/00_preflight.py
```

The full hydrated manuscript remains under `docs/manuscript/`; this overview
and the listed `02_methodology.md`/`99_references.md` are placeholder-free
sections for the repository-standard view. Version is 0.1.0.
