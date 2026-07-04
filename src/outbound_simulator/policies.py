from __future__ import annotations

from outbound_simulator.models import (
    Action,
    CampaignPolicy,
    Decision,
    EngagementEvent,
    Lead,
    ReplyIntent,
    SenderHealth,
)


class GuardedOutboundPolicy:
    """Deterministic policy layer that turns events into safe next actions."""

    def __init__(self, policy: CampaignPolicy | None = None) -> None:
        self.policy = policy or CampaignPolicy()

    def decide(
        self,
        lead: Lead,
        history: list[EngagementEvent],
        sender_health: SenderHealth,
    ) -> Decision:
        touch = len(history) + 1

        if sender_health.bounce_rate > self.policy.max_daily_bounce_rate:
            return Decision(
                lead.id,
                Action.PAUSE,
                "sender health is above the allowed bounce threshold",
                touch,
                {"bounce_rate": round(sender_health.bounce_rate, 4)},
            )

        if lead.fit_score < self.policy.min_fit_score_to_send:
            return Decision(
                lead.id,
                Action.SUPPRESS,
                "lead fit score is below the campaign threshold",
                touch,
                {"fit_score": lead.fit_score},
            )

        if not history:
            return Decision(lead.id, Action.SEND, "first safe touch approved", touch)

        latest = history[-1]
        if latest.reply_intent == ReplyIntent.UNSUBSCRIBE:
            return Decision(lead.id, Action.SUPPRESS, "unsubscribe request detected", touch)

        if latest.reply_intent == ReplyIntent.INTERESTED:
            return Decision(
                lead.id,
                Action.ROUTE_TO_HUMAN,
                "positive intent should be handled by a person",
                touch,
                {"confidence": latest.confidence},
            )

        if latest.reply_intent in {ReplyIntent.OBJECTION, ReplyIntent.WRONG_PERSON}:
            if latest.confidence >= self.policy.human_route_confidence:
                return Decision(
                    lead.id,
                    Action.ROUTE_TO_HUMAN,
                    "reply requires contextual judgment",
                    touch,
                    {"intent": latest.reply_intent.value, "confidence": latest.confidence},
                )
            return Decision(
                lead.id,
                Action.REWRITE,
                "low-confidence objection should be clarified before sending",
                touch,
            )

        if latest.reply_intent == ReplyIntent.NEGATIVE:
            return Decision(lead.id, Action.SUPPRESS, "negative reply detected", touch)

        opened_count = sum(1 for event in history if event.opened)
        if opened_count >= self.policy.rewrite_after_opens:
            return Decision(
                lead.id,
                Action.REWRITE,
                "multiple opens without reply suggest the message should be reframed",
                touch,
                {"opens": opened_count},
            )

        if len(history) >= self.policy.max_touches:
            return Decision(lead.id, Action.SUPPRESS, "maximum touch count reached", touch)

        return Decision(lead.id, Action.SEND, "next follow-up is within policy", touch)
