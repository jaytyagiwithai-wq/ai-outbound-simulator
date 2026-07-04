import unittest

from outbound_simulator.evals import DEFAULT_REPLY_EVALS, classify_reply, run_reply_classifier_eval
from outbound_simulator.models import ReplyIntent


class ReplyClassifierEvalTest(unittest.TestCase):
    def test_classifies_unsubscribe(self) -> None:
        self.assertEqual(ReplyIntent.UNSUBSCRIBE, classify_reply("Remove me from this campaign."))

    def test_default_eval_suite_is_perfect_for_baseline_rules(self) -> None:
        result = run_reply_classifier_eval(DEFAULT_REPLY_EVALS)

        self.assertEqual(result.total, result.correct)
        self.assertEqual(1.0, result.accuracy)


if __name__ == "__main__":
    unittest.main()
