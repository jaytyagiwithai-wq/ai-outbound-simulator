# Architecture

The simulator is split into small domain layers that mirror a production AI automation system.

## Core objects

- `Lead`: ICP fit, risk, persona, and routing context.
- `EngagementEvent`: opens, clicks, reply intent, and classifier confidence.
- `CampaignPolicy`: touch limits, sender-health thresholds, fit thresholds, and rewrite rules.
- `Decision`: the next action and its reason.

## Decision loop

1. Load or generate a lead.
2. Evaluate sender health and lead fit.
3. Send the first touch only if the lead is eligible.
4. Convert behavior into an engagement event.
5. Decide whether to continue, rewrite, suppress, pause, or route to a human.
6. Record metrics for evals and policy comparison.

## Production mapping

- API: receives campaign goals, leads, and policy configuration.
- Queue: schedules touches and retries.
- Worker: runs classification, policy decisions, and draft generation.
- Review UI: shows high-risk drafts and human handoffs.
- Audit log: stores policy version, reason codes, and final outcomes.

The important design principle is that generated text is never the system of record. The policy decision and audit trail are.
