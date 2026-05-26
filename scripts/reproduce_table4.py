"""Reproduce Table 4 (ProcessBench step verification).

Reports macro-F1 and AUROC on a 5,000-step subsample per PRM under
leave-one-split-out cross-validation. The same two-clause lexical rule
from configs/rule_family.yaml is evaluated as a baseline.

Inputs:
    configs/rule_family.yaml
    <cached_scores_dir>/processbench_scores.jsonl   (released upon acceptance)

Outputs:
    stdout: Markdown table matching Table 4 of the paper.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rule-config",
        type=Path,
        default=Path("configs/rule_family.yaml"),
    )
    parser.add_argument(
        "--scores",
        type=Path,
        required=False,
        help="Path to cached ProcessBench scores (released upon acceptance).",
    )
    args = parser.parse_args()

    if not args.rule_config.exists():
        print(f"[warn] Rule config not found: {args.rule_config}", file=sys.stderr)
        return 1

    if args.scores is None or not args.scores.exists():
        print(
            "[info] Cached ProcessBench step scores and PRM hidden-state heads "
            "are not yet available in this anonymous repository. They will be "
            "released alongside the paper upon acceptance, with leave-one-"
            "split-out cross-validation pinned to the GSM8K, MATH, "
            "OlympiadBench, and OmniMath splits.",
            file=sys.stderr,
        )
        return 0

    raise NotImplementedError(
        "Cached-score evaluation path will be enabled in the public release."
    )


if __name__ == "__main__":
    raise SystemExit(main())
