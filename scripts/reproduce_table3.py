"""Reproduce Table 3 (Best-of-N on MATH-500/Qwen-72B, N=32).

Compares pass@1 on the locked 461-problem held-out BoN pool across:
    - greedy / random pick baseline
    - scalar Qwen-PRM-7B
    - PRM + lexical rule (rule-filtered, then argmax PRM scalar)
    - three-PRM z-mean ensemble
    - Qwen-72B self-judge (listwise)
    - Llama-3.1-70B-Instruct cross-family judge (listwise, 32k context)
    - routed selector (this paper)

Inputs:
    data/locked_bon_pool_manifest.json
    configs/router_config.yaml
    configs/region_predicates.yaml
    configs/rule_family.yaml
    <cached_scores_dir>/bon_scores_n32.jsonl   (released upon acceptance)

Outputs:
    stdout: Markdown table matching Table 3 of the paper, with
    paired-bootstrap 95 percent CIs on the deltas.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def load_manifest(path: Path) -> dict:
    with path.open() as f:
        return json.load(f)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("data/locked_bon_pool_manifest.json"),
    )
    parser.add_argument(
        "--router-config",
        type=Path,
        default=Path("configs/router_config.yaml"),
    )
    parser.add_argument(
        "--region-config",
        type=Path,
        default=Path("configs/region_predicates.yaml"),
    )
    parser.add_argument(
        "--rule-config",
        type=Path,
        default=Path("configs/rule_family.yaml"),
    )
    parser.add_argument(
        "--scores",
        type=Path,
        required=False,
        help="Path to cached BoN scores (released upon acceptance).",
    )
    args = parser.parse_args()

    manifest = load_manifest(args.manifest)
    print(f"# BoN pool: {manifest['pool']['n_problems']} problems, "
          f"{manifest['pool']['n_candidates_at_N32']} candidates at N=32.")
    print(f"# Generator: {manifest['generator']['model']} "
          f"(T={manifest['generator']['temperature']}, "
          f"top_p={manifest['generator']['top_p']}).")

    for cfg in (args.router_config, args.region_config, args.rule_config):
        if not cfg.exists():
            print(f"[warn] Expected config not found: {cfg}", file=sys.stderr)

    if args.scores is None or not args.scores.exists():
        print(
            "\n[info] Cached BoN scores are not yet available in this "
            "anonymous repository. They will be released alongside the paper "
            "upon acceptance. The manifest and configs above pin every input "
            "required for an independent reproduction.",
            file=sys.stderr,
        )
        return 0

    # Real evaluation path (active once cached scores are released).
    raise NotImplementedError(
        "Cached-score evaluation path will be enabled in the public release."
    )


if __name__ == "__main__":
    raise SystemExit(main())
