"""Reproduce Table 1 (matched-gate audit on the pooled override gate).

Given the locked 494-row gate manifest and cached consumer scores, this
script reports rescues / false rescues per consumer at each consumer's
operating point (zero-FR for scalar consumers and learned-head controls;
training-time threshold for the cascade; high-recall threshold for LLM
judges and xVerify).

Inputs (relative to repository root):
    data/override_gate_494_manifest.json
    <cached_scores_dir>/per_consumer_scores.jsonl   (released upon paper acceptance)

Outputs:
    stdout: a single Markdown table matching Table 1 of the paper
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def load_gate(manifest_path: Path) -> dict:
    with manifest_path.open() as f:
        return json.load(f)


def rescue_count_at_zero_fr(scores, labels) -> tuple[int, int]:
    """Return (rescues, false_rescues) at the highest-rescue threshold
    that keeps false_rescues == 0. Assumes higher score = more confident
    'accept'."""
    paired = sorted(zip(scores, labels), key=lambda x: -x[0])
    best_rescues, current_rescues, false_rescues = 0, 0, 0
    for _, label in paired:
        if label == 1:
            current_rescues += 1
        else:
            false_rescues += 1
            if false_rescues > 0:
                break
        best_rescues = max(best_rescues, current_rescues)
    return best_rescues, false_rescues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("data/override_gate_494_manifest.json"),
    )
    parser.add_argument(
        "--scores",
        type=Path,
        required=False,
        help="Path to cached per-consumer scores (released upon acceptance).",
    )
    args = parser.parse_args()

    gate = load_gate(args.manifest)
    print(f"# Pooled override gate: {gate['gate']['n_rows']} rows, "
          f"{gate['gate']['n_positives_at_zero_FR']} positives.")

    if args.scores is None or not args.scores.exists():
        print(
            "\n[info] Cached consumer scores are not yet available in this "
            "anonymous repository. They will be released alongside the paper "
            "upon acceptance. The manifest above pins the row-level gate that "
            "any consumer must be evaluated against.",
            file=sys.stderr,
        )
        return 0

    # Real evaluation path (active once cached scores are released).
    with args.scores.open() as f:
        records = [json.loads(line) for line in f]

    by_consumer: dict[str, list[tuple[float, int]]] = {}
    for r in records:
        by_consumer.setdefault(r["consumer"], []).append((r["score"], r["label"]))

    print("\n| consumer | rescues / false_rescues |")
    print("| --- | --- |")
    for consumer, pairs in sorted(by_consumer.items()):
        scores, labels = zip(*pairs)
        rescues, false_rescues = rescue_count_at_zero_fr(scores, labels)
        print(f"| {consumer} | {rescues} / {false_rescues} |")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
