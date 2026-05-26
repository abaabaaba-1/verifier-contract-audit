# Third-Party Licenses and Artifact Manifest

This file lists every external artifact (dataset, model checkpoint, software
tool) used in the audit, with a pointer to its official source. We use each
artifact for non-commercial academic research consistent with the terms of its
official release. License names below indicate the family of license under
which the artifact is currently distributed; the authoritative license text is
governed by the upstream source and may be updated by upstream maintainers.
Reviewers and downstream users should obtain each artifact directly from the
source link and consult the source for the authoritative terms.

---

## Datasets

| Artifact | License family (as released) | Source |
| --- | --- | --- |
| MATH (incl. MATH-500 split) | permissive open license; see source | https://github.com/hendrycks/math |
| OmniMath | academic research release; see source | https://omni-math.github.io/ |
| AI-MO mathematical olympiad resources | open release; see source | https://huggingface.co/AI-MO |
| ProcessBench | permissive open license; see source | https://github.com/QwenLM/ProcessBench |
| HaluEval | permissive open license; see source | https://github.com/RUCAIBox/HaluEval |
| TruthfulQA | permissive open license; see source | https://github.com/sylinrl/TruthfulQA |
| CommonsenseQA | research release; see source | https://www.tau-nlp.org/commonsenseqa |

Specific revisions and splits used in our held-out partitions are pinned by
problem ID in `data/locked_bon_pool_manifest.json`,
`data/override_gate_494_manifest.json`, and
`data/alternative_gates_manifest.json`.

---

## Learned-verifier checkpoints (process reward models and answer checkers)

| Checkpoint | Source |
| --- | --- |
| Qwen2.5-Math-PRM-7B | https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B |
| Qwen2.5-Math-PRM-72B | https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B |
| Skywork-o1-Open-PRM-Qwen-2.5-7B | https://huggingface.co/Skywork/Skywork-o1-Open-PRM-Qwen-2.5-7B |
| math-shepherd-mistral-7b-prm | https://huggingface.co/peiyi9979/math-shepherd-mistral-7b-prm |
| ArmoRM-Llama3-8B-v0.1 | https://huggingface.co/RLHFlow/ArmoRM-Llama3-8B-v0.1 |
| CompassVerifier-7B / CompassVerifier-32B | https://huggingface.co/opencompass |
| xVerify | see the xVerify project page |

Each checkpoint is used under the license attached to its official release; the
upstream model card is the authoritative source for license terms.

---

## Generator and judge models

| Model | Source |
| --- | --- |
| Qwen2.5-72B-Instruct | https://huggingface.co/Qwen/Qwen2.5-72B-Instruct |
| Llama-3.1-70B-Instruct | https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct |
| GPT-4o | https://platform.openai.com/ (commercial API access) |
| DeepSeek-V3 | https://huggingface.co/deepseek-ai/DeepSeek-V3 |
| Gemini-2.5-Flash | https://ai.google.dev/ (commercial API access) |

Each model is accessed under the license or terms of service attached to its
official release or API endpoint. For commercial-API models, we retain only
judge decisions on the override gate and the BoN pool; raw response text is
not redistributed.

---

## Software

| Tool | Source |
| --- | --- |
| Math-Verify | https://github.com/huggingface/Math-Verify |
| Hugging Face Transformers | https://github.com/huggingface/transformers |
| scikit-learn (probe regression) | https://github.com/scikit-learn/scikit-learn |
| PyTorch | https://github.com/pytorch/pytorch |
| NumPy / SciPy | https://numpy.org / https://scipy.org |

Each tool is used under the license attached to its official release.

---

## Notes

- The license names and license families above reflect the public release at
  the time of this audit. The upstream source is the authoritative source for
  license terms; any apparent inconsistency between this manifest and an
  upstream license should be reported via the anonymous-review interface, and
  the upstream source governs.
- Our derivative outputs (manifests, configs, and cached score summaries that
  will be released in this repository upon paper acceptance) are released
  under the Apache License 2.0; see `LICENSE`.
