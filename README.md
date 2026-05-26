# Verifier Contract Audit — Code and Data Companion

Anonymous companion repository for the paper:

> **Beyond the Scalar: A Contract-Level Audit of Process Reward Models**
> (under review, ARR 2026 May cycle)

This repository contains the configurations, manifest files, and analysis scripts
needed to inspect and (where artifacts permit) reproduce the audit reported in
the paper.

---

## Contents

```
.
├── README.md                              this file
├── THIRD_PARTY_LICENSES.md                license + version manifest for every
│                                           external dataset, checkpoint, and tool
├── LICENSE                                license for the code in this repository
│                                           (Apache-2.0)
├── configs/
│   ├── router_config.yaml                 routed selector composition rule,
│   │                                       region map, calibration head settings
│   ├── region_predicates.yaml             frozen static predicates for R1–R5
│   └── rule_family.yaml                   two-clause lexical rule definition,
│                                           contradiction cue list, body-length
│                                           threshold provenance
├── data/
│   ├── locked_bon_pool_manifest.json      461 held-out MATH-500 problem IDs,
│   │                                       generator config, N=8/16/32 budgets
│   ├── override_gate_494_manifest.json    pooled override gate (494 rows, 275
│   │                                       positives) row-level metadata
│   └── alternative_gates_manifest.json    five alternative gate constructions
│                                           (three judge-defined, one Math-Verify
│                                           external, plus the headline pooled
│                                           gate)
├── results/
│   ├── alpha_beta_table.json              region-head calibration outcomes
│   │                                       (composition weights, calibration n,
│   │                                       held-out accuracy)
│   ├── region_coverage.json               per-cell region coverage for the
│   │                                       routed selector across pools
│   └── bon_summary.json                   pass@1 numbers per system, per N,
│                                           with paired-bootstrap CIs
└── scripts/
    ├── reproduce_table1.py                override-gate audit (Table 1)
    ├── reproduce_table3.py                Best-of-N pool (Table 3)
    └── reproduce_table4.py                ProcessBench step verification
                                            (Table 4)
```

---

## Scope of this companion release

This repository is the audit's **inspection layer**. It contains:

- The **frozen contract artifacts**: rule definition, region predicates, router
  composition rule, calibration outcomes.
- The **locked pool manifests**: row-level IDs and metadata so a reviewer can
  reconstruct the held-out partitions exactly.
- **Reproduction entry points**: scripts that pin every audit table to a
  manifest plus a cached score file.

This repository does **not** redistribute:

- The raw text of candidates, problems, or step rationales. These are owned by
  the upstream dataset releases (MATH-500, OmniMath, AI-MO, ProcessBench,
  HaluEval, TruthfulQA, CommonsenseQA) and must be downloaded under their own
  licenses. Manifests refer to candidates by stable IDs.
- Model checkpoints (Qwen2.5-Math-PRM, Skywork-o1-Open-PRM, math-shepherd,
  ArmoRM, CompassVerifier, xVerify, Qwen2.5-72B-Instruct,
  Llama-3.1-70B-Instruct, etc.). These are accessed via their official Hugging
  Face releases.
- Cached score arrays for the full N=32 BoN pool. These will be released
  separately upon paper acceptance via a permanent archival mirror; their hashes
  are pinned in `data/locked_bon_pool_manifest.json` for integrity verification.

See `THIRD_PARTY_LICENSES.md` for the full license inventory and access
instructions.

---

## Reproducing the audit

Each table in the paper is pinned to a manifest plus a script:

| Table / Result | Manifest | Script |
| --- | --- | --- |
| Table 1 (override-gate audit) | `data/override_gate_494_manifest.json` | `scripts/reproduce_table1.py` |
| Table 3 (BoN, MATH-500/Qwen-72B) | `data/locked_bon_pool_manifest.json` | `scripts/reproduce_table3.py` |
| Table 4 (ProcessBench) | (released with cached scores upon acceptance) | `scripts/reproduce_table4.py` |
| Figure 2 (probes) | `configs/region_predicates.yaml` + cached PRM hidden states | (probe script, released with hidden-state cache upon acceptance) |

Reproduction scripts are inference-only on frozen public checkpoints. No model
training or fine-tuning is required.

---

## Anonymity

This repository is released for anonymous review via
[anonymous.4open.science](https://anonymous.4open.science). No author names,
affiliations, or contact information appear in the source, the commit history,
or in any file. References to the paper use a venue-neutral placeholder
("the paper"). Upon acceptance the same content will be republished at a
permanent non-anonymous URL with full provenance.

---

## License

Code in this repository is released under the Apache License 2.0 (see
`LICENSE`). External datasets and model checkpoints retain their own licenses
as documented in `THIRD_PARTY_LICENSES.md`.
