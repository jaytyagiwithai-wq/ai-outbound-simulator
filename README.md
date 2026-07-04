# AI Outbound Simulator

A portfolio-grade lab for testing AI-assisted outbound workflows before they touch real customers.

The project models lead behavior, sender-health guardrails, reply intent classification, adaptive follow-up policy, and human handoff decisions. It is intentionally domain-general: the same primitives apply to sales, recruiting, partnerships, customer research, and founder-led outreach.

## Why this exists

AI outreach systems are easy to demo and hard to trust. A serious system needs more than generated copy:

- state transitions that prevent runaway follow-ups
- reply interpretation with confidence and escalation
- sender-health checks before more messages are sent
- measurable outcomes per policy version
- repeatable simulations for prompt and workflow experiments

This repo is a small, testable version of that thinking.

## What is included

- Deterministic lead simulation with personas and behavior events
- Policy engine for `send`, `rewrite`, `pause`, `suppress`, and `route_to_human`
- Reply intent classifier baseline with an eval harness
- Campaign-level sender safety thresholds
- CLI for running simulations and exporting JSON
- Architecture and roadmap docs
- Unit tests suitable for CI

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m outbound_simulator.cli --leads 25 --seed 7
python -m unittest
```

## Example output

```json
{
  "leads": 25,
  "meetings_booked": 4,
  "suppressed": 2,
  "human_routes": 5,
  "rewrites": 8,
  "sender_health": "clear"
}
```

## Repo signals

This is designed to show:

- AI product judgment: the system optimizes for qualified outcomes, not message volume.
- LLM engineering maturity: classification and generation sit behind evals and guardrails.
- Automation engineering: policies are deterministic, observable, and schedulable.
- Full-stack readiness: the core domain layer can power an API, worker, or dashboard.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md).
