# AI Outbound Simulator

A small simulation project for testing outbound workflow rules before they touch real customers.

The project models lead behavior, sender-health checks, reply intent classification, follow-up rules, and human handoff decisions. It is not tied to any one company or CRM. The same pieces can be used for sales, recruiting, partnerships, customer research, or founder-led outreach.

## Why this exists

AI outreach systems are easy to demo and hard to trust. The hard parts usually sit around the generated copy:

- state transitions that prevent runaway follow-ups
- reply interpretation with confidence and escalation
- sender-health checks before more messages are sent
- measurable outcomes per policy version
- repeatable simulations for prompt and workflow experiments

This repo is a simple place to test those rules without needing a live mailbox or a real campaign.

## What is included

- Deterministic lead simulation with personas and behavior events
- Policy engine for `send`, `rewrite`, `pause`, `suppress`, and `route_to_human`
- Reply intent classifier baseline with a small eval harness
- Campaign-level sender safety thresholds
- CLI for running simulations and exporting JSON
- Architecture notes and a roadmap
- Unit tests and a GitHub Actions workflow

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

## Notes

The current implementation is deliberately boring in a few places. The classifier is rule-based, the leads are synthetic, and the simulator is deterministic. That makes the behavior easy to test before swapping in model calls, CRM data, or a UI.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md).
