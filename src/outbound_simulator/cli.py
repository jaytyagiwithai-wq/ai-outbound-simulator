from __future__ import annotations

import argparse
import json

from outbound_simulator.evals import DEFAULT_REPLY_EVALS, run_reply_classifier_eval
from outbound_simulator.simulator import run_simulation


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the AI outbound simulator.")
    parser.add_argument("--leads", type=int, default=25, help="Number of synthetic leads.")
    parser.add_argument("--seed", type=int, default=7, help="Deterministic random seed.")
    parser.add_argument(
        "--include-evals",
        action="store_true",
        help="Include baseline reply classifier eval results.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    payload: dict[str, object] = run_simulation(args.leads, args.seed).to_dict()
    if args.include_evals:
        eval_result = run_reply_classifier_eval(DEFAULT_REPLY_EVALS)
        payload["reply_classifier_eval"] = {
            "total": eval_result.total,
            "correct": eval_result.correct,
            "accuracy": round(eval_result.accuracy, 4),
        }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
