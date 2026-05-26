# Third-Party Licenses and Artifact Manifest

This file lists every external artifact (dataset, model checkpoint, software
tool) used in the audit, with its license, access URL, and version identifier
where available. Our use of each artifact is for non-commercial academic
research consistent with its stated intended use. Reviewers should obtain each
artifact from its official distribution channel under its respective license.

---

## Datasets

| Artifact | License (as released) | Source |
| --- | --- | --- |
| MATH (incl. MATH-500 split) | MIT | https://github.com/hendrycks/math |
| OmniMath | Custom academic release; see source | https://omni-math.github.io/ |
| AI-MO mathematical olympiad resources | Open release (see Hugging Face card) | https://huggingface.co/AI-MO |
| ProcessBench | Apache 2.0 | https://github.com/QwenLM/ProcessBench |
| HaluEval | MIT | https://github.com/RUCAIBox/HaluEval |
| TruthfulQA | Apache 2.0 | https://github.com/sylinrl/TruthfulQA |
| CommonsenseQA | Released under the dataset card terms | https://www.tau-nlp.org/commonsenseqa |

Specific revisions / splits used in our held-out partitions are pinned by
problem ID in `data/locked_bon_pool_manifest.json`,
`data/override_gate_494_manifest.json`, and
`data/alternative_gates_manifest.json`.

---

## Learned-verifier checkpoints (process reward models and answer checkers)

| Checkpoint | License (as released) | Source |
| --- | --- | --- |
| Qwen2.5-Math-PRM-7B | Apache 2.0 | https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B |
| Qwen2.5-Math-PRM-72B | Apache 2.0 | https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B |
| Skywork-o1-Open-PRM-Qwen-2.5-7B | Skywork Community License | https://huggingface.co/Skywork/Skywork-o1-Open-PRM-Qwen-2.5-7B |
| math-shepherd-mistral-7b-prm | Apache 2.0 | https://huggingface.co/peiyi9979/math-shepherd-mistral-7b-prm |
| ArmoRM-Llama3-8B-v0.1 | Llama 3 Community License | https://huggingface.co/RLHFlow/ArmoRM-Llama3-8B-v0.1 |
| CompassVerifier-7B / CompassVerifier-32B | Apache 2.0 | https://huggingface.co/opencompass |
| xVerify | As released by the authors of the xVerify paper | (see xVerify project page) |

---

## Generator and judge models

| Model | License (as released) | Source |
| --- | --- | --- |
| Qwen2.5-72B-Instruct | Tongyi Qianwen License | https://huggingface.co/Qwen/Qwen2.5-72B-Instruct |
| Llama-3.1-70B-Instruct | Llama 3.1 Community License | https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct |
| GPT-4o | Commercial API access | https://platform.openai.com/ |
| DeepSeek-V3 | DeepSeek License | https://huggingface.co/deepseek-ai/DeepSeek-V3 |
| Gemini-2.5-Flash | Commercial API access | https://ai.google.dev/ |

For commercial-API models (GPT-4o, Gemini), only judge decisions on the
494-row pooled override gate were retained; raw response text is not
redistributed.

---

## Software

| Tool | License | Source |
| --- | --- | --- |
| Math-Verify | Apache 2.0 | https://github.com/huggingface/Math-Verify |
| Hugging Face Transformers | Apache 2.0 | https://github.com/huggingface/transformers |
| scikit-learn (probe regression) | BSD 3-Clause | https://github.com/scikit-learn/scikit-learn |
| PyTorch | BSD-style | https://github.com/pytorch/pytorch |
| NumPy / SciPy | BSD-style | https://numpy.org / https://scipy.org |

---

## Notes

- License names above reflect the public release at the time of audit. License
  texts are governed by the upstream source; please consult the source for the
  authoritative terms.
- Any apparent inconsistency between this manifest and an upstream license
  should be reported via the anonymous-review interface; the upstream source
  is authoritative.
- Our derivative outputs (manifests, configs, cached score summaries published
  in this repository) are released under Apache 2.0 (see `LICENSE`).
