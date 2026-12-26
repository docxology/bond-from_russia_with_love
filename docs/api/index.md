# API index — LURES (bond-from_russia_with_love)

The package `from_russia_with_love` implements the frozen `bond_api`
`MissionProvider`; the provider entry point is `mission.py`.

| Module | Surface |
| --- | --- |
| `entrapment_engine.py` | Entrapment playbook and lure-bite probability profiles. |
| `bait_allocation.py` | Exact 0/1 knapsack lure-budget allocation. |
| `sigint.py` | Layered XOR keystream SIGINT capture simulation. |
| `direction_finding.py` | Four-site TDOA emitter geolocation (Gauss-Newton). |
| `courier_schedule.py` | EDF and exact subset-DP courier rendezvous scheduling. |
| `handoff_protocol.py` | Challenge/response defector handoff state machine. |
| `scenario.py` | Deterministic mission scenario inputs and data. |
| `mission.py` | `MissionProvider` adapter returning the mission outcome, provenance, and debrief. |
| `manuscript_variables.py` | Hydrates the manuscript `{{TOKEN}}` values from computed outputs. |

See `docs/manuscript/02_methodology.md` for the computational method and
`docs/architecture.md` for the package architecture.
