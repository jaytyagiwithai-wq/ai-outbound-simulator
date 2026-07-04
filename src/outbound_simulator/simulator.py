from __future__ import annotations

import random
from dataclasses import asdict, dataclass

from outbound_simulator.models import (
    Action,
    CampaignPolicy,
    EngagementEvent,
    Lead,
    ReplyIntent,
    SenderHealth,
)
from outbound_simulator.policies import GuardedOutboundPolicy


PERSONAS = ["skeptical_operator", "busy_founder", "growth_lead", "technical_buyer"]


@dataclass(frozen=True)
class SimulationResult:
    leads: int
    meetings_booked: int
    suppressed: int
    human_routes: int
    rewrites: int
    sends: int
    sender_health: str

    def to_dict(self) -> dict[str, int | str]:
        return asdict(self)


def make_leads(count: int, seed: int) -> list[Lead]:
    rng = random.Random(seed)
    leads: list[Lead] = []
    for index in range(count):
        leads.append(
            Lead(
                id=f"lead-{index + 1:03}",
                company=f"Company {index + 1}",
                title=rng.choice(["Founder", "VP Sales", "Growth Lead", "Ops Manager"]),
                persona=rng.choice(PERSONAS),
                fit_score=round(rng.uniform(0.25, 0.95), 2),
                risk_score=round(rng.uniform(0.0, 0.35), 2),
            )
        )
    return leads


def sample_event(lead: Lead, touch: int, rng: random.Random) -> EngagementEvent:
    open_probability = min(0.75, 0.22 + lead.fit_score * 0.55)
    opened = rng.random() < open_probability
    clicked = opened and rng.random() < 0.18

    reply_roll = rng.random()
    if lead.fit_score > 0.72 and reply_roll < 0.2:
        intent = ReplyIntent.INTERESTED
    elif lead.risk_score > 0.25 and reply_roll < 0.18:
        intent = ReplyIntent.UNSUBSCRIBE
    elif touch > 2 and opened and reply_roll < 0.16:
        intent = ReplyIntent.OBJECTION
    elif reply_roll < 0.04:
        intent = ReplyIntent.WRONG_PERSON
    elif reply_roll < 0.07:
        intent = ReplyIntent.NEGATIVE
    else:
        intent = ReplyIntent.NO_REPLY

    return EngagementEvent(
        lead_id=lead.id,
        touch=touch,
        opened=opened,
        clicked=clicked,
        reply_intent=intent,
        confidence=round(rng.uniform(0.65, 0.94), 2),
    )


def run_simulation(
    lead_count: int = 25,
    seed: int = 7,
    policy: CampaignPolicy | None = None,
) -> SimulationResult:
    rng = random.Random(seed)
    policy_engine = GuardedOutboundPolicy(policy)
    campaign_policy = policy or CampaignPolicy()
    sender_health = SenderHealth(sent=0, bounced=0)

    meetings_booked = 0
    suppressed = 0
    human_routes = 0
    rewrites = 0
    sends = 0

    for lead in make_leads(lead_count, seed):
        history: list[EngagementEvent] = []
        for _ in range(campaign_policy.max_touches + 1):
            decision = policy_engine.decide(lead, history, sender_health)
            if decision.action == Action.SEND:
                sends += 1
                bounced = rng.random() < lead.risk_score * 0.04
                sender_health = SenderHealth(
                    sent=sender_health.sent + 1,
                    bounced=sender_health.bounced + int(bounced),
                )
                history.append(sample_event(lead, decision.touch, rng))
                continue

            if decision.action == Action.REWRITE:
                rewrites += 1
                history.append(sample_event(lead, decision.touch, rng))
                continue

            if decision.action == Action.ROUTE_TO_HUMAN:
                human_routes += 1
                if history and history[-1].reply_intent == ReplyIntent.INTERESTED:
                    meetings_booked += 1
                break

            if decision.action == Action.SUPPRESS:
                suppressed += 1
                break

            if decision.action == Action.PAUSE:
                break

    return SimulationResult(
        leads=lead_count,
        meetings_booked=meetings_booked,
        suppressed=suppressed,
        human_routes=human_routes,
        rewrites=rewrites,
        sends=sends,
        sender_health=sender_health.status,
    )
