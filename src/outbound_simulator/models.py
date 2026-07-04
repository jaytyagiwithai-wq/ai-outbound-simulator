from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class ReplyIntent(str, Enum):
    INTERESTED = "interested"
    OBJECTION = "objection"
    OUT_OF_OFFICE = "out_of_office"
    UNSUBSCRIBE = "unsubscribe"
    WRONG_PERSON = "wrong_person"
    NO_REPLY = "no_reply"
    NEGATIVE = "negative"
    UNKNOWN = "unknown"


class Action(str, Enum):
    SEND = "send"
    REWRITE = "rewrite"
    PAUSE = "pause"
    SUPPRESS = "suppress"
    ROUTE_TO_HUMAN = "route_to_human"


@dataclass(frozen=True)
class Lead:
    id: str
    company: str
    title: str
    persona: str
    fit_score: float
    risk_score: float = 0.0

    def __post_init__(self) -> None:
        if not 0 <= self.fit_score <= 1:
            raise ValueError("fit_score must be between 0 and 1")
        if not 0 <= self.risk_score <= 1:
            raise ValueError("risk_score must be between 0 and 1")


@dataclass(frozen=True)
class CampaignPolicy:
    max_touches: int = 4
    max_daily_bounce_rate: float = 0.03
    min_fit_score_to_send: float = 0.45
    human_route_confidence: float = 0.72
    rewrite_after_opens: int = 3


@dataclass(frozen=True)
class EngagementEvent:
    lead_id: str
    touch: int
    opened: bool
    clicked: bool
    reply_intent: ReplyIntent = ReplyIntent.NO_REPLY
    confidence: float = 1.0


@dataclass(frozen=True)
class Decision:
    lead_id: str
    action: Action
    reason: str
    touch: int
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class SenderHealth:
    sent: int = 0
    bounced: int = 0

    @property
    def bounce_rate(self) -> float:
        if self.sent == 0:
            return 0.0
        return self.bounced / self.sent

    @property
    def status(self) -> str:
        if self.bounce_rate >= 0.03:
            return "watch"
        return "clear"
