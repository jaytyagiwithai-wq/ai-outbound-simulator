import unittest

from outbound_simulator.models import (
    Action,
    CampaignPolicy,
    EngagementEvent,
    Lead,
    ReplyIntent,
    SenderHealth,
)
from outbound_simulator.policies import GuardedOutboundPolicy


class GuardedOutboundPolicyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = GuardedOutboundPolicy(CampaignPolicy())
        self.lead = Lead(
            id="lead-1",
            company="ExampleCo",
            title="Founder",
            persona="busy_founder",
            fit_score=0.8,
        )

    def test_routes_interested_replies_to_human(self) -> None:
        event = EngagementEvent("lead-1", 1, opened=True, clicked=False, reply_intent=ReplyIntent.INTERESTED)

        decision = self.policy.decide(self.lead, [event], SenderHealth(sent=1, bounced=0))

        self.assertEqual(Action.ROUTE_TO_HUMAN, decision.action)

    def test_suppresses_low_fit_leads(self) -> None:
        low_fit = Lead("lead-2", "TinyCo", "Analyst", "skeptical_operator", fit_score=0.2)

        decision = self.policy.decide(low_fit, [], SenderHealth())

        self.assertEqual(Action.SUPPRESS, decision.action)

    def test_rewrites_after_repeated_opens_without_reply(self) -> None:
        history = [
            EngagementEvent("lead-1", 1, opened=True, clicked=False),
            EngagementEvent("lead-1", 2, opened=True, clicked=False),
            EngagementEvent("lead-1", 3, opened=True, clicked=False),
        ]

        decision = self.policy.decide(self.lead, history, SenderHealth(sent=3, bounced=0))

        self.assertEqual(Action.REWRITE, decision.action)


if __name__ == "__main__":
    unittest.main()
