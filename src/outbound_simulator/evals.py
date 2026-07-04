from __future__ import annotations

from dataclasses import dataclass

from outbound_simulator.models import ReplyIntent


def classify_reply(text: str) -> ReplyIntent:
    normalized = text.lower()
    if any(token in normalized for token in ["unsubscribe", "remove me", "stop emailing"]):
        return ReplyIntent.UNSUBSCRIBE
    if any(token in normalized for token in ["book", "demo", "interested", "send times"]):
        return ReplyIntent.INTERESTED
    if any(token in normalized for token in ["not interested", "no thanks", "bad fit"]):
        return ReplyIntent.NEGATIVE
    if any(token in normalized for token in ["wrong person", "not my area", "ask finance"]):
        return ReplyIntent.WRONG_PERSON
    if any(token in normalized for token in ["too expensive", "already use", "budget"]):
        return ReplyIntent.OBJECTION
    if any(token in normalized for token in ["out of office", "ooo", "back on"]):
        return ReplyIntent.OUT_OF_OFFICE
    return ReplyIntent.UNKNOWN


@dataclass(frozen=True)
class EvalCase:
    text: str
    expected: ReplyIntent


@dataclass(frozen=True)
class EvalResult:
    total: int
    correct: int

    @property
    def accuracy(self) -> float:
        if self.total == 0:
            return 0.0
        return self.correct / self.total


def run_reply_classifier_eval(cases: list[EvalCase]) -> EvalResult:
    correct = sum(1 for case in cases if classify_reply(case.text) == case.expected)
    return EvalResult(total=len(cases), correct=correct)


DEFAULT_REPLY_EVALS = [
    EvalCase("Can you send times for a demo next week?", ReplyIntent.INTERESTED),
    EvalCase("Please unsubscribe me from this list.", ReplyIntent.UNSUBSCRIBE),
    EvalCase("We already use a vendor and have no budget.", ReplyIntent.OBJECTION),
    EvalCase("Wrong person, ask our RevOps lead.", ReplyIntent.WRONG_PERSON),
    EvalCase("No thanks, this is a bad fit.", ReplyIntent.NEGATIVE),
    EvalCase("I am out of office until Monday.", ReplyIntent.OUT_OF_OFFICE),
]
