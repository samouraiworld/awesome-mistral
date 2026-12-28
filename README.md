# Awesome Mistral [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Last Updated](https://img.shields.io/github/last-commit/samouraiworld/awesome-mistral)

> A curated list of awesome resources, tools, libraries, and projects for the Mistral AI ecosystem.

An independent community directory of Mistral AI models, developer tools, research and product updates. Mistral publishes both open-weight models and proprietary services; each model has its own license and availability conditions.

Curated for AI engineers, researchers and developers. Inclusion does not imply endorsement by Mistral AI or compatibility with every Mistral model.

**Last editorial review: 2026-12-28.** Reviewed regularly (target weekly, never more than 31 days); see the [audit and sources](audits/2026-12-28.md), [maintenance process](MAINTENANCE.md), and [security policy](SECURITY.md). Star counts are rounded down snapshots from that review, not quality scores.

**Legend:**

- 🧠 Official Mistral AI
- 🌍 Community project
- 🧪 Experimental

## Contents

- [Latest Updates](#latest-updates)
- [Why Mistral?](#why-mistral)
- [Official Mistral Resources](#official-mistral-resources)
- [Model Families](#model-families)
- [Community Fine-Tuned Models](#community-fine-tuned-models)
- [SDKs & APIs](#sdks--apis)
- [Inference & Deployment](#inference--deployment)
- [Fine-Tuning & Training](#fine-tuning--training)
- [Model Merging & Quantization](#model-merging--quantization)
- [Agents & Orchestration](#agents--orchestration)
- [Tooling & Dev Experience](#tooling--dev-experience)
- [Community Projects](#community-projects)
- [Demos & Examples](#demos--examples)
- [Tutorials & Guides](#tutorials--guides)
- [Benchmarks & Evaluation](#benchmarks--evaluation)
- [Research & Papers](#research--papers)
- [Talks & Media](#talks--media)
- [Ecosystem & Community](#ecosystem--community)
- [Contributing](#contributing)
- [License](#license)

## Latest Updates

Three recent major highlights (publication or availability dates). Full history: [Mistral News](https://mistral.ai/news/), the [product release notes](https://docs.mistral.ai/resources/release-notes), and this repository's [dated audits](audits/2026-12-28.md).

- **2026-12-22 · [Mistral Discovery](https://mistral.ai/news/mistral-discovery/)** – New AI-for-science team with partners including CNRS, INRIA, École Polytechnique, CERN, ASML and Samsung, highlighting quantum-matter preprints plus Mistral 5 math traces and a WebGPU demo.
- **2026-12-21 · [Voxtral 3.1 audio family](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family)** – Four Public Preview STT and TTS API models (`voxtral-*-3-1`, unchanged pricing): 54 offline STT languages (incl. Cantonese), 2 GB long-audio, and 39-language / 43-voice TTS.
- **2026-12-17 · [Mistral 5 Nano and Flash (NemoChonks)](https://mistral.ai/news/mistral-5/)** – Public Preview MoE models co-pretrained with NVIDIA (Nano 95.2B/6.7B active, Flash 422.1B/24.1B active, 1M context, vision, MXFP4 weights) under the Mistral 5 Ecosystem Open-Weight License.

**Upcoming retirements:** Codestral 25.08 (`codestral-2508`) on **2026-12-31**; Mistral Large 3, Medium 3.5, and three early-2026 Voxtral models on **2027-04-30** ([model catalog](https://docs.mistral.ai/models)). Past due: third-party `zai-glm-5-2` passed its 2026-10-31 retirement date while its card still says Deprecated; use `zai-glm-5-3` or `zai-glm-5-4`. Downloadable weights and hosted API availability are separate.

## Why Mistral?

Capabilities and deployment options vary by model and hosting provider:

| Aspect | What to check |
|--------|-------------------|
| **Open Weights** | Models like Mistral 5 Flash and Nano (Mistral 5 Ecosystem Open-Weight License), Large 4 (Mistral Ecosystem Open-Weight License), Medium 3.5 (Modified MIT), Large 3, Small 4, and Ministral are open-weight, enabling local deployment subject to each model's license |
| **Efficiency** | Mistral 5 Flash (422.1B/24.1B active), Mistral 5 Nano (95.2B/6.7B active, fits 1× H100/H200), Large 4 (~1T/52B active), Small 4 (119B/6.5B active) and Large 3 (675B/41B active) use MoE parameter routing; Ministral 3B/8B/14B are optimized for edge |
| **European Sovereignty** | Regional inference and deployment options; verify the selected region, processing terms and service-specific controls |
| **Cost Efficiency** | Compare current API prices with the infrastructure and operating costs of self-hosting |
| **Innovation** | MoE architectures, hybrid reasoning models, formal proof agents (Leanstral), and streaming speech models |
| **Full-Stack Platform** | Forge (enterprise model training) + Mistral Compute / AI Cloud (European GPU cloud) + Studio (agents & apps) + Vibe (unified work & coding agent) |

## Official Mistral Resources

- 🧠 [AI Studio (la Plateforme)](https://mistral.ai/products/studio/) – Developer console featuring Managed Agents, Workflows (GA; self-serve billing starts Feb 2027), Knowledge (Public Preview), Connectors (MCP), API keys, and model access.
- 🧠 [Mistral AI](https://mistral.ai) – Official company website with product information and announcements.
- 🧠 [Mistral AI Documentation](https://docs.mistral.ai) – Comprehensive API documentation, guides, and model specifications.
- 🧠 [Mistral AI GitHub](https://github.com/mistralai) – Official GitHub organization and public repositories.
- 🧠 [Mistral Compute (AI Cloud)](https://mistral.ai/cloud/compute/) – GPU infrastructure for training and inference; consult the product page for deployment options and access.
- 🧠 [Mistral Cookbook](https://github.com/mistralai/cookbook) – Official notebooks and examples for common use cases.
- 🧠 [Mistral Forge](https://mistral.ai/news/forge) – Enterprise platform for training frontier-grade models on proprietary data.
- 🧠 [Mistral Vibe](https://github.com/mistralai/mistral-vibe) ⭐ 5k+ – Native CLI coding agent with skills, subagents, hooks and PR tracking; requires Python 3.12+. Checked release: [3.2.9](https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.9) (2026-12-23); minimum security baseline is 2.25.5 ([MAI-2026-003](https://docs.mistral.ai/resources/release-notes), [CVE-2026-93993](https://github.com/advisories/GHSA-92v2-hh9v-6vj5)). Vibe CLI text is excluded from Vibe output watermarking.
- 🧠 [mistral-common](https://github.com/mistralai/mistral-common) – Official tokenization and pre-processing library (prerelease `v2.0.0rc1` adds `tekken.json` v15 for Mistral 5).
- 🧠 [mistral-finetune](https://github.com/mistralai/mistral-finetune) – ⚠️ Archived, no longer maintained – use [Axolotl](https://github.com/axolotl-ai-cloud/axolotl), [Unsloth](https://github.com/unslothai/unsloth), or Hugging Face [TRL](https://github.com/huggingface/trl) instead.
- 🧠 [mistral-inference](https://github.com/mistralai/mistral-inference) ⭐ 10k+ – ⚠️ Archived, no longer maintained – use [vLLM](https://github.com/vllm-project/vllm), [mistral.rs](https://github.com/EricLBuehler/mistral.rs), or the Mistral API instead.
- 🧠 [Model Lifecycle Policy](https://docs.mistral.ai/inference/model-lifecycle) – Official Labs → Preview → GA → Deprecated → Retired policy; individual model cards carry retirement dates.
- 🧠 [NVSentinel provider for Mistral Compute](https://github.com/mistralai/nvsentinel-provider-mistral) – Apache 2.0 Kubernetes provider that lets NVIDIA NVSentinel reboot GPU nodes through the Mistral Compute API; requires an existing NVSentinel deployment and credentials.
- 🧠 [Output Marking and Detection](https://docs.mistral.ai/resources/ai-act-output-marking) – C2PA Content Credentials and Keyrings watermarking documentation; always on for eligible Vibe outputs (excluding Vibe CLI text), opt-in on API/Studio, with a detection API and public PDF check page.
- 🧠 [Vibe](https://mistral.ai/products/vibe/) – Mistral's unified agent (formerly le Chat) across web, mobile, Desktop (macOS, Windows, Linux x86-64; opt-in local security plugin), CLI, and VS Code; combines Chat, Work (including Vibe Slides), and Vibe Code.

## Model Families

### Flagship Models (API)

Snapshot checked on **2026-12-28** against the [model catalog](https://docs.mistral.ai/models) and [pricing](https://docs.mistral.ai/inference/pricing). License refers to downloadable weights where available; API usage has separate service terms. Mistral 5 Flash (`mistral-5-flash` / `mistral-5-0-flash`) and Mistral 5 Nano (`mistral-5-nano` / `mistral-5-0-nano`) launched in Public Preview on 2026-12-17 with configurable `reasoning_effort` (`low`, `high` default, `max`). Large 4 (`mistral-large-4-0`) has been GA since 2026-11-05; `reasoning_effort="none"` returns HTTP 400 (default is `high`). Large 3 and Medium 3.5 were deprecated on 2026-10-31 (retirement 2027-04-30; `mistral-medium-latest` still appears on the deprecated Medium 3.5 card), and Codestral 25.08 on 2026-11-30 (retirement 2026-12-31); the remaining table rows are GA. Context is the advertised window, not a hardware requirement.

Mistral Cloud also hosts selected third-party open-weight models unmodified (not Mistral models): [Z.ai GLM 5.4](https://docs.mistral.ai/models/zai-glm-5-4) (`zai-glm-5-4`, GA, Loop Transformer, multimodal, 1M context, $1.40/M input, $0.18/M cached, $4.40/M output), [Z.ai GLM 5.3](https://docs.mistral.ai/models/zai-glm-5-3) (`zai-glm-5-3`, GA, 1M context), [Z.ai GLM 5.3 Flash](https://docs.mistral.ai/models/zai-glm-5-3-flash) (`zai-glm-5-3-flash`, GA, 1M context), and [DeepSeek V4.1 Flash 1017](https://docs.mistral.ai/models/deepseek-v4-flash-1017) (`deepseek-v4-1-flash-1017`, Public Preview, 1M context). [Z.ai GLM 5.2](https://docs.mistral.ai/models/zai-glm-5-2) (`zai-glm-5-2`) passed its 2026-10-31 retirement date while its card still says Deprecated.

Modified MIT is revenue-restricted, unlike standard MIT: the [Medium 3.5 license](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE), [Devstral 2 license](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512/blob/main/LICENSE) and [Timestral license](https://huggingface.co/mistralai/Timestral-209M/blob/main/LICENSE) restrict rights for companies or employers whose preceding-month consolidated revenue exceeds $20M. The [Mistral Ecosystem Open-Weight License](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE) used by Large 4 has no revenue threshold, but a licensee or affiliate operating a Model-as-a-Service business needs a separate commercial license before commercial use (internal use and Mistral's own products are exempt). The [Mistral 5 Ecosystem Open-Weight License](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md) used by Mistral 5 Flash and Nano is stricter: a separate commercial license is required for any use of the model or its derivatives if the licensee or any affiliate operates a Model-as-a-Service business, or if their combined revenue exceeds $1B over any consecutive 12 months. Exemptions cover only temporary internal testing, evaluation or benchmarking without third-party access, and use through Mistral's official products (ongoing internal production use by a covered licensee is not exempt). Mistral's docs cards and release notes label Mistral 5 "Mistral Ecosystem Open-Weight"; the license shipped with the Hugging Face weights (`LICENSE.md`) is titled "Mistral 5 Ecosystem Open-Weight License". Read the version-specific terms before deployment.

| Model | Context | License | Best For |
|-------|---------|---------|----------|
| **[Mistral 5 Flash](https://docs.mistral.ai/models/mistral-5-flash)** | 1M | Mistral 5 Ecosystem Open-Weight | Public Preview; multimodal coding and agentic MoE (422.1B / 24.1B active, 256k max output); $0.21/M input ($0.025 cached), $0.60/M output |
| **[Mistral 5 Nano](https://docs.mistral.ai/models/mistral-5-nano)** | 1M | Mistral 5 Ecosystem Open-Weight | Public Preview; high-volume multimodal reasoning and agentic MoE (95.2B / 6.7B active, 256k max output); $0.105/M input ($0.0125 cached), $0.30/M output |
| **[Mistral Large 4](https://docs.mistral.ai/models/mistral-large-4-0)** | 1M | Mistral Ecosystem Open-Weight | Multimodal, with low/medium/high reasoning (1.05T MoE / 52B active); $0.70/M input, $2.10/M output tokens |
| **Mistral Small 4** | 256k | Apache 2.0 | Hybrid reasoning + coding + multimodal (119B MoE / 6.5B active) |
| **Mistral Large 3** | 256k | Apache 2.0 | Complex reasoning, multilingual, coding, vision (675B / 41B active); API deprecated, replaced by Large 4 |
| **Mistral Medium 3.5** | 256k | Modified MIT | Unified reasoning, coding, and vision (128B dense); API deprecated, replaced by Large 4 |
| **Ministral 3** | 256k | Apache 2.0 | Low-latency, cost-sensitive and edge applications (3B / 8B / 14B, with vision) |
| **Mistral OCR 4.1** | — | Proprietary | Document parsing with bounding boxes, block labels & block-level confidence scores, 170 languages ($4/1k pages) |

### Open-Weight Models

> Entries marked *(legacy)* are older models retained for self-hosting and reproducibility. Dates below are published API retirement dates from the [official model catalog](https://docs.mistral.ai/models); some model pages still say Deprecated after that date. Downloadable weights do not establish live API availability.

#### General Purpose & Reasoning

- 🧠 [Magistral Small 1.2](https://huggingface.co/mistralai/Magistral-Small-2509) – Open 24B multimodal reasoning model (Apache 2.0, 128k context, `[THINK]` tokens). *(legacy – published API retirement 2026-07-31; reasoning now lives in Small 4 / Large 4)*
- 🧠 [Mistral 5 Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) – Public Preview multimodal MoE (422.1B total / 24.1B active, 1M context, 256k max output, low/high/max `reasoning_effort`) co-pretrained with NVIDIA via the Nemotron Coalition; MXFP4 weights (~241 GiB, 2–4× Blackwell, 4× H200 or 8× H100) under the Mistral 5 Ecosystem Open-Weight License; model card recommends the reference vLLM fork at [mistral/Mistral5-NemoChonk-Preview](https://github.com/mistral/Mistral5-NemoChonk-Preview) (unverified GitHub org).
- 🧠 [Mistral 5 Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) – Public Preview multimodal MoE (95.2B total / 6.7B active, 1M context, 256k max output, low/high/max `reasoning_effort`) co-pretrained with NVIDIA via the Nemotron Coalition; MXFP4 weights (~58 GiB, runs on 1× H100/H200 or 1× Blackwell) under the Mistral 5 Ecosystem Open-Weight License; model card recommends the reference vLLM fork at [mistral/Mistral5-NemoChonk-Preview](https://github.com/mistral/Mistral5-NemoChonk-Preview) (unverified GitHub org).
- 🧠 [Mistral Large 3](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512) – General-purpose MoE (675B / 41B active) with reasoning and vision. *(API deprecated 2026-10-31, published retirement 2027-04-30, superseded by Large 4)*
- 🧠 [Mistral Large 4](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) – Natively multimodal MoE (~1T total; 49B active per token, 52B including embeddings and output layers) with 1M context and low/medium/high reasoning, under the Mistral Ecosystem Open-Weight License. An [NVFP4 checkpoint](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4) targets Blackwell GPUs; vLLM (recommended) and SGLang are the documented serving paths; Transformers and llama.cpp GGUFs are also covered.
- 🧠 [Mistral Medium 3.5](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) – Dense model (128B) unifying instruction-following, reasoning, and coding with 256k context and configurable `reasoning_effort`. *(API deprecated 2026-10-31, published retirement 2027-04-30, superseded by Large 4)*
- 🧠 [Mistral Multimodal Embed (Clipstral)](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) – 1.24B-parameter dual encoder (409M vision transformer, 50M spatio-temporal video encoder, 783M text tower) producing shared 1,024-dimensional embeddings for images, 16-frame video clips and multilingual text of any length; Apache 2.0 with self-contained inference code; demos and notebook in [mistral/mistral-multimodal-embed](https://github.com/mistral/mistral-multimodal-embed).
- 🧠 [Mistral Small 3.2](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506) – High-performance dense 24B model (v3.2). *(legacy – published API retirement 2026-07-31, superseded by Small 4)*
- 🧠 [Mistral Small 4](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) – Hybrid MoE (119B / 6.5B active) unifying reasoning, coding, and multimodal. Configurable `reasoning_effort`.
- 🧠 [Mixtral 8x22B](https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1) – MoE model (141B total / 39B active). *(legacy – API retired 2025-03-30)*

#### Edge & On-Device (Ministral)

- 🧠 [Ministral 14B](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512) – Dense edge model with vision (14B).
- 🧠 [Ministral 3B](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) – Ultralight model for mobile/browser (3B).
- 🧠 [Ministral 8B](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) – High-performance edge model with vision (8B).

#### Coding & Agentic (Devstral)

- 🧠 [Devstral 2](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512) – 123B coding model (Modified MIT License). Mistral reports 72.2% on SWE-bench Verified. *(legacy – published API retirement 2026-07-31, superseded by Medium 3.5, itself deprecated in favor of Large 4)*
- 🧠 [Devstral Small 2](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) – 24B coding model (Apache 2.0) for local agents. Mistral reports 68.0% on SWE-bench Verified. *(legacy – published API retirement 2026-03-31)*

#### Multimodal (Pixtral)

- 🧠 [Pixtral 12B](https://huggingface.co/mistralai/Pixtral-12B-2409) – Efficient vision-language model. *(legacy – published API retirement 2025-12-31, superseded by Ministral 3 14B)*
- 🧠 [Pixtral Large](https://huggingface.co/mistralai/Pixtral-Large-Instruct-2411) – 124B multimodal model building on Mistral Large 2. *(legacy – published API retirement 2026-05-31; vision now native in Large 4)*

#### Audio & Speech (Voxtral)

- 🧠 [Voxtral Mini 3B](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) – Compact speech understanding model (Apache 2.0). *(legacy – published API retirement 2026-05-31; its API successor Mini Transcribe 2 is itself deprecated in favor of Voxtral Mini Transcribe 3)*
- 🧠 [Voxtral Mini 4B Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) – Natively streaming speech-to-text, sub-500ms latency, 13 languages (Apache 2.0). *(API deprecated 2026-10-31, published retirement 2027-04-30, superseded by Mini Transcribe Realtime 3)*
- 🧠 [Voxtral Mini 4B Realtime Arabic](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic) – Streaming transcription for Arabic dialects, Modern Standard Arabic and code-switching; approximately 4.4B parameters, BF16 weights, Apache 2.0. Fine-tuned from the February 2026 Realtime model.
- 🧠 [Voxtral Small 24B](https://huggingface.co/mistralai/Voxtral-Small-24B-2507) – High-accuracy speech understanding and transcription (Apache 2.0).
- 🧠 [Voxtral TTS](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) – 4B text-to-speech model, 9 languages, 24 kHz output (CC BY-NC 4.0). *(API deprecated 2026-10-31, published retirement 2027-04-30, superseded by TTS 3)*

#### Time Series (Timestral)

- 🧠 [Timestral](https://github.com/mistralai/timestral) – Zero-shot probabilistic forecasting on CPU or GPU; 5M / 28M / 123M / 209M checkpoints under Modified MIT, 32,768 historical timesteps and 21 output quantiles. [Weights](https://huggingface.co/mistralai/Timestral-209M) and model cards cover covariates and forecast-horizon limits.

### Audio APIs (Voxtral 3 & 3.1)

Four **Voxtral 3.1** models launched in Public Preview on **2026-12-21** at the same prices as the **2026-10-20** Voxtral 3.0 models; all eight are proprietary services with no downloadable weights listed on their cards. Standard prices below were checked against the [pricing page](https://docs.mistral.ai/inference/pricing).

| Model | Fixed API ID | Standard price | Purpose |
| --- | --- | --- | --- |
| [Mini Transcribe 3.1](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-1) | `voxtral-mini-transcribe-3-1` | $0.0035/min | Offline STT, diarization, `speaker_references`, 2–5 candidate language forcing, up to 2 GB audio, 54 languages (incl. Cantonese) |
| [Mini Transcribe Realtime 3.1](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-1) | `voxtral-mini-transcribe-realtime-3-1` | $0.008/min | Mistral-reported sub-500ms streaming STT with end-of-turn detection, on-demand flush, diarization, `speaker_references` and multi-language forcing across 46 languages/dialects |
| [Mini TTS 3.1](https://docs.mistral.ai/models/voxtral-mini-tts-3-1) | `voxtral-mini-tts-3-1` | $13/M characters | Expressive offline/streaming TTS across 39 languages, 50+ dialects, 43 preset voices, instant/pro voice cloning, emotion/pace/pause tags and phoneme hints |
| [Small Transcribe 3.1](https://docs.mistral.ai/models/voxtral-small-transcribe-3-1) | `voxtral-small-transcribe-3-1` | $0.004/min | Flagship offline STT and diarization with `speaker_references`, multi-language forcing and long-audio support across 54 languages |

The [Voice Agents SDK](https://docs.mistral.ai/studio/audio/voice-agents/overview) combines audio, a language model and tool calls for browser, local and telephony applications. Phone integrations require enterprise access at launch. Voice Agents has separate per-minute pricing; consult the pricing page before deployment. Pin fixed `*-3-1` IDs for Voxtral 3.1: the 3.0 models ([Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0), [Mini Transcribe Realtime 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0), [Mini TTS 3](https://docs.mistral.ai/models/voxtral-mini-tts-3-0), [Small Transcribe 3](https://docs.mistral.ai/models/voxtral-small-transcribe-3-0)) remain Public Preview and still hold the `-latest` aliases (`voxtral-mini-transcribe-latest`, `voxtral-mini-transcribe-realtime-latest`, `voxtral-mini-tts-latest`, `voxtral-small-transcribe-latest`), while `voxtral-mini-latest` and `voxtral-mini-realtime-latest` still appear on deprecated February 2026 cards.

### Specialized Models

- 🧠 [Clipstral](https://docs.mistral.ai/models/mistral-multimodal-embed) – API card for [Mistral Multimodal Embed](#general-purpose--reasoning) (`v1.0`, GA; no pricing row listed as of 2026-12-28).
- 🧠 [Codestral 25.08](https://docs.mistral.ai/models/codestral-25-08) – Proprietary API model for fill-in-the-middle code completion (`codestral-2508`, 128k context); no downloadable weights listed for this version. *(API deprecated 2026-11-30, published retirement 2026-12-31)*
- 🧠 [Codestral Embed](https://docs.mistral.ai/models/codestral-embed-25-05) – API embedding model for code retrieval (`codestral-embed`).
- 🧠 [Leanstral 1.5](https://huggingface.co/mistralai/Leanstral-1.5-119B-A6B) – Lean 4 formal proof agent (119B / 6.5B active, Apache 2.0). Mistral reports 587/672 solved PutnamBench problems. *(legacy – published API retirement 2026-09-30 for `labs-leanstral-1-5`; no hosted successor named)*
- 🧠 [LIDstral Arabic](https://huggingface.co/mistralai/LIDstral-Arabic) – Apache 2.0 text language/dialect classifier for Arabic script, using fastText, an MLP stacker and calibrated probabilities across 51 classes; includes non-Arabic languages that share the script.
- 🧠 [Mistral Crash Dynamics (Crashtral)](https://docs.mistral.ai/models/mistral-crash-dynamics-0-1) – 1.5B physics foundation model (`mistral-crash-dynamics-0-1`, docs card titled "Crashstral", GA; blog describes early preview with open weights planned for January 2027) predicting full-vehicle frontal crash deformation from finite-element meshes; not intended for certification or homologation.
- 🧠 [Mistral Embed](https://docs.mistral.ai/models/mistral-embed-23-12) – API embedding model for text retrieval (`mistral-embed`).
- 🧠 [Mistral Moderation 2](https://docs.mistral.ai/models/mistral-moderation-26-03) – Content moderation with 128k context and jailbreaking, dangerous, and criminal detection (API `mistral-moderation-2603`, free).
- 🧠 [Mistral OCR 4.1](https://mistral.ai/news/ocr-4/) – Document intelligence with bounding boxes, block classification, and page/block/word-level confidence scores across 170 languages (API `mistral-ocr-4-1`; `mistral-ocr-latest` and `mistral-ocr-4` alias to it; $4/1k pages, $2 with Batch API).
- 🧠 [Shieldstral](https://huggingface.co/mistralai/Shieldstral-1.0-3B) – Policy-adaptive multimodal safety classifier (3.8B total, Apache 2.0): accepts plain-language moderation policies at inference time, no retraining required.

#### Robotics (Robostral)

- 🧠 [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) – Embodied navigation model (8B) using a single RGB camera for wheeled, legged, and flying robots; Mistral reports 76.6% success on unseen R2R-CE environments (proprietary, enterprise access).

## Community Fine-Tuned Models

Historical community fine-tunes of earlier Mistral models, retained for reproducibility and comparison. These fixed releases are not current-model recommendations; check their model cards, licenses and hardware requirements.

### Instruction & Chat

- 🌍 [Dolphin-2.8-Mistral-7B](https://huggingface.co/dphn/dolphin-2.8-mistral-7b-v02) – Uncensored model by Eric Hartford.
- 🌍 [Hermes-2-Pro-Mistral-7B](https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B) – Function calling and JSON mode specialist.
- 🌍 [Nous-Hermes-2-Mistral-7B-DPO](https://huggingface.co/NousResearch/Nous-Hermes-2-Mistral-7B-DPO) – DPO-enhanced with strong benchmark scores.
- 🌍 [OpenChat-3.5-0106](https://huggingface.co/openchat/openchat-3.5-0106) – Mistral-based model trained with C-RLFT.
- 🌍 [OpenHermes-2.5-Mistral-7B](https://huggingface.co/teknium/OpenHermes-2.5-Mistral-7B) – Instruction-tuned Mistral 7B model by Teknium.
- 🌍 [Zephyr-7B-beta](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta) – Mistral 7B fine-tune trained with DPO by Hugging Face H4.

### Specialized

- 🌍 [Mistral-7B-OpenOrca](https://huggingface.co/Open-Orca/Mistral-7B-OpenOrca) – Trained on OpenOrca dataset.
- 🌍 [MistralLite](https://huggingface.co/amazon/MistralLite) – AWS-optimized with 32k context window.
- 🌍 [WizardMath-7B-V1.1](https://huggingface.co/WizardLMTeam/WizardMath-7B-V1.1) – Math-specialized Mistral fine-tune.

### Quantized Model Collections

- 🌍 [bartowski](https://huggingface.co/bartowski) – High-quality GGUF quantizations.
- 🌍 [TheBloke](https://huggingface.co/TheBloke) – Extensive GGUF/AWQ/GPTQ quantized model repository.

## SDKs & APIs

### Official SDKs

Checked releases: Python [3.14.0](https://github.com/mistralai/client-python/releases/tag/v3.14.0) (2026-12-22 on [PyPI](https://pypi.org/project/mistralai/3.14.0/) and GitHub; [RELEASES.md](https://github.com/mistralai/client-python/blob/main/RELEASES.md), [v3.0.0 migration guide](https://github.com/mistralai/client-python/blob/v3.0.0/MIGRATION.md)) and TypeScript [4.3.0](https://github.com/mistralai/client-ts/releases/tag/v4.3.0) (2026-12-21 on [npm registry](https://registry.npmjs.org/@mistralai/mistralai/4.3.0), 2026-12-22 on GitHub; [RELEASES.md](https://github.com/mistralai/client-ts/blob/main/RELEASES.md), following major breaking release 4.0.0). Both SDKs ship breaking changes in minor versions (e.g. TS 4.3.0 removed `RealtimeSessionOptions.verbatim` from the stable surface; Python 3.14.0 removed beta observability operations). Python 3.14.0 also added `audio.sessions.delete()` and `workflows.runs.stream_run_history()`. Both SDKs include `watermarking.detect()`. Companion Python packages on PyPI: `mistralai-agents` (1.2.1) for [Managed Agents](https://docs.mistral.ai/studio/agents/overview) and `mistralai-workflows` (4.4.0; Workflows GA announced 2026-12-17, v3 public support ends May 2027).

**Security:** [MAI-2026-002](https://docs.mistral.ai/resources/release-notes) documents compromised SDK releases from May 2026, including Python `mistralai` 2.4.6 and npm `@mistralai/mistralai` 2.2.2–2.2.4. Consult the advisory for the full affected-package list and remediation; these releases are not recommended.

- 🧠 [client-python](https://github.com/mistralai/client-python) – Official Python client library.
- 🧠 [client-ts](https://github.com/mistralai/client-ts) – Official TypeScript/JavaScript client library.

### Community SDKs

- 🌍 [@ai-sdk/mistral](https://ai-sdk.dev/providers/ai-sdk-providers/mistral) – Vercel AI SDK provider.
- 🌍 [@langchain/mistralai](https://docs.langchain.com/oss/javascript/integrations/chat/mistral) – LangChain.js integration.
- 🌍 [mistral.rs](https://github.com/EricLBuehler/mistral.rs) ⭐ 7k+ – Rust inference with ISQ, LoRA, quantization.

## Inference & Deployment

### High-Performance Inference

- 🌍 [ExLlamaV2](https://github.com/turboderp-org/exllamav2) – ⚠️ Archived, no longer maintained – the upstream README points to [ExLlamaV3](https://github.com/turboderp-org/exllamav3) for continued development.
- 🌍 [ExLlamaV3](https://github.com/turboderp-org/exllamav3) – Successor to ExLlamaV2: EXL3 quantization (QTIP-based), tensor/expert-parallel inference, continuous batching and speculative decoding for consumer GPUs.
- 🌍 [llama.cpp](https://github.com/ggml-org/llama.cpp) ⭐ 141k+ – CPU/GPU inference with GGUF quantization.
- 🌍 [SGLang](https://github.com/sgl-project/sglang) ⭐ 40k+ – Fast serving with RadixAttention.
- 🌍 [Text Generation Inference](https://github.com/huggingface/text-generation-inference) ⭐ 10k+ – ⚠️ Archived, no longer maintained – use vLLM or SGLang instead.
- 🌍 [vLLM](https://github.com/vllm-project/vllm) ⭐ 99k+ – High-throughput serving with PagedAttention; documented serving path for Mistral Large 4 and Ministral 3 (Mistral 5 Public Preview model cards recommend the reference vLLM fork under `github.com/mistral`, an unverified GitHub org).

### Local Inference

- 🌍 [GPT4All](https://www.nomic.ai/gpt4all) – Local inference with Mistral support.
- 🌍 [Jan](https://jan.ai) – Open-source ChatGPT alternative running locally.
- 🌍 [LM Studio](https://lmstudio.ai) – Desktop GUI for local LLMs.
- 🌍 [Msty](https://msty.ai) – Desktop app for running local LLMs.
- 🌍 [Ollama](https://ollama.com) ⭐ 191k+ – Simple CLI for local Mistral models.
- 🧪 [voxtral.c](https://github.com/antirez/voxtral.c) – Experimental C inference for Voxtral Mini 4B Realtime. Activity watch: last upstream push 2026-02-15; verify compatibility before use.

### Cloud & Container Deployment

- 🌍 [LocalAI](https://github.com/mudler/LocalAI) ⭐ 51k+ – OpenAI-compatible local API server.
- 🌍 [MLC LLM](https://github.com/mlc-ai/mlc-llm) ⭐ 23k+ – Universal deployment (iOS/Android); check supported model architectures before deployment.
- 🌍 [SkyPilot](https://github.com/skypilot-org/skypilot) ⭐ 11k+ – Run on any cloud with cost optimization.
- 🌍 [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) ⭐ 15k+ – NVIDIA's optimized inference engine for Mistral models on NVIDIA GPUs.

## Fine-Tuning & Training

### Fine-Tuning Frameworks

- 🌍 [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) ⭐ 12k+ – Streamlined LoRA/QLoRA/full fine-tuning.
- 🌍 [Hugging Face PEFT](https://github.com/huggingface/peft) ⭐ 22k+ – Parameter-Efficient Fine-Tuning.
- 🌍 [Hugging Face TRL](https://github.com/huggingface/trl) ⭐ 20k+ – RLHF and DPO training.
- 🌍 [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) ⭐ 76k+ – Unified fine-tuning framework.
- 🌍 [torchtune](https://github.com/meta-pytorch/torchtune) ⭐ 5k+ – ⚠️ No longer maintained – development wound down in 2025; use Axolotl or Unsloth instead.
- 🌍 [Unsloth](https://github.com/unslothai/unsloth) ⭐ 85k+ – Fine-tuning and local inference tools; performance depends on the model and hardware.

### Training Infrastructure

- 🌍 [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) ⭐ 43k+ – Distributed training optimization.
- 🌍 [Hugging Face Accelerate](https://github.com/huggingface/accelerate) ⭐ 9k+ – Simple distributed training.

## Model Merging & Quantization

### Model Merging

- 🌍 [LazyMergeKit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb) – Colab notebook for easy merging.
- 🌍 [MergeKit](https://github.com/arcee-ai/mergekit) ⭐ 7k+ – Toolkit for merging LLMs (SLERP, TIES, DARE).

### Quantization Tools

- 🌍 [AutoAWQ](https://github.com/casper-hansen/AutoAWQ) – ⚠️ Archived, no longer maintained – use bitsandbytes or llama.cpp GGUF instead.
- 🌍 [AutoGPTQ](https://github.com/AutoGPTQ/AutoGPTQ) ⭐ 5k+ – ⚠️ Archived, no longer maintained – use bitsandbytes or llama.cpp GGUF instead.
- 🌍 [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) ⭐ 8k+ – 4-bit and 8-bit quantization.
- 🌍 [GGUF](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md) ⭐ 16k+ – Quantization format specification.

## Agents & Orchestration

### Agent Frameworks

- 🌍 [AutoGen](https://github.com/microsoft/autogen) ⭐ 62k+ – ⚠️ Archived according to its upstream README, with no bug or security fixes; retained only as a historical migration reference. Upstream directs users to [Microsoft Agent Framework](https://github.com/microsoft/agent-framework); verify Mistral support before migrating.
- 🌍 [CrewAI](https://github.com/crewAIInc/crewAI) ⭐ 62k+ – Multi-agent orchestration.
- 🌍 [Diel Cloud](https://github.com/aeonfun/diel-cloud) – Autonomous agent framework (formerly Aeon) that runs unattended on GitHub Actions and drives Mistral Vibe as one of eleven coding-agent harnesses behind a single contract, with quality scoring and persistent memory.
- 🌍 [Haystack](https://github.com/deepset-ai/haystack) ⭐ 27k+ – End-to-end NLP framework.
- 🌍 [LangChain](https://github.com/langchain-ai/langchain) ⭐ 151k+ – LLM app framework with native Mistral support.
- 🌍 [LlamaIndex](https://github.com/run-llama/llama_index) ⭐ 53k+ – Data framework for RAG with Mistral.
- 🌍 [LobeHub](https://github.com/lobehub/lobehub) ⭐ 86k+ – Agent operations platform (formerly Lobe Chat) that hires, schedules, and reports on a fleet of AI agents.
- 🌍 [PydanticAI](https://github.com/pydantic/pydantic-ai) ⭐ 21k+ – Type-safe AI agent framework.
- 🌍 [RocketRide](https://github.com/rocketride-org/rocketride-server) ⭐ 19k+ – C++ AI pipeline engine with dedicated Mistral text/vision nodes, Python/TypeScript SDKs, and a visual IDE.
- 🌍 [Semantic Kernel](https://github.com/microsoft/semantic-kernel) ⭐ 28k+ – Microsoft's AI orchestration SDK.

### Function Calling & Structured Output

- 🌍 [Instructor](https://github.com/567-labs/instructor) ⭐ 14k+ – Structured outputs with Pydantic.
- 🌍 [Marvin](https://github.com/PrefectHQ/marvin) ⭐ 6k+ – AI functions with type hints.
- 🧠 [Mistral Function Calling](https://docs.mistral.ai/inference/conversations/function-calling) – Native function calling docs.
- 🌍 [Outlines](https://github.com/dottxt-ai/outlines) ⭐ 16k+ – Guaranteed structured generation.

## Tooling & Dev Experience

### IDE Extensions & Code Assistants

- 🌍 [Aider](https://github.com/Aider-AI/aider) ⭐ 50k+ – AI pair programming in terminal. Activity watch: last upstream push 2026-05-22.
- 🌍 [Continue](https://github.com/continuedev/continue) ⭐ 36k+ – Open-source AI code assistant (VSCode/JetBrains).
- 🌍 [Tabby](https://github.com/TabbyML/tabby) ⭐ 33k+ – ⚠️ Archived on 2026-12-09, no longer maintained – use [Continue](https://github.com/continuedev/continue) or [Vibe for Code](https://docs.mistral.ai/vibe/code/overview) instead.
- 🧠 [Vibe for Code](https://docs.mistral.ai/vibe/code/overview) – Mistral Vibe's coding mode for a local checkout through the CLI or VS Code, or a remote repository through Vibe Code Web; includes setup and other IDE integration guides.

### Development Tools

- 🧪 [Agent Standup](https://github.com/Atoll92/agent-standup) – VS Code extension, CLI and macOS app that visualizes local Mistral Vibe sessions as a team call. Its reader is upstream-tested on Vibe 2.26.1; Vibe 3 subagent events require support for the renamed `agents.*` tools and are not recognized by the current reader.
- 🌍 [Langfuse](https://github.com/langfuse/langfuse) ⭐ 39k+ – Open-source LLM observability.
- 🌍 [LiteLLM](https://github.com/BerriAI/litellm) ⭐ 66k+ – Unified API for 100+ LLMs.
- 🧠 [Mistral CLI](https://github.com/mistralai/cli) – Official standalone macOS/Linux binaries with SHA-256 checksums (binary distribution, not source). Checked release: [0.26.1](https://github.com/mistralai/cli/releases/tag/cli/v0.26.1) (2026-12-23); minor releases are often breaking (e.g. 0.26.0 stopped injecting app `POSTGRES_*` database settings into the app's agent in `mistral deploy`/`mistral dev`, favoring explicit worker `"database"` bindings), so read release notes before upgrading.
- 🌍 [Phoenix](https://github.com/Arize-ai/phoenix) ⭐ 12k+ – ML observability for LLM apps.
- 🌍 [Promptfoo](https://github.com/promptfoo/promptfoo) ⭐ 28k+ – LLM evaluation and red-teaming.
- 🌍 [Weights & Biases](https://wandb.ai) – Experiment tracking with LLM support.

## Community Projects

### Chat Interfaces

- 🌍 [LibreChat](https://github.com/LibreChat-AI/LibreChat) ⭐ 48k+ – Multi-model chat interface.
- 🌍 [Open WebUI](https://github.com/open-webui/open-webui) ⭐ 162k+ – Self-hosted ChatGPT-like UI.

### RAG & Knowledge Management

- 🌍 [Khoj](https://github.com/khoj-ai/khoj) ⭐ 38k+ – AI second brain.
- 🌍 [LocalGPT](https://github.com/PromtEngineer/localGPT) ⭐ 22k+ – Chat with documents locally.
- 🌍 [Onyx](https://github.com/onyx-dot-app/onyx) ⭐ 33k+ – Enterprise Q&A over internal docs (formerly Danswer).
- 🌍 [PrivateGPT](https://github.com/zylon-ai/private-gpt) ⭐ 57k+ – Private document Q&A.
- 🌍 [Quivr](https://github.com/The-Vibe-Company/quivr) ⭐ 39k+ – Personal knowledge base.

### Specialized Applications

- 🌍 [Fabric](https://github.com/danielmiessler/Fabric) ⭐ 45k+ – AI augmentation framework.
- 🌍 [GPT Researcher](https://github.com/assafelovic/gpt-researcher) ⭐ 31k+ – Autonomous research agent.
- 🌍 [OpenHands](https://github.com/OpenHands/OpenHands) ⭐ 96k+ – AI software engineer (formerly OpenDevin).

## Demos & Examples

### Official Examples

See the [Mistral Cookbook](https://github.com/mistralai/cookbook) for notebooks covering RAG, tools, agents and embeddings.

- 🧠 [Agentic Search Guide](https://docs.mistral.ai/studio/search/agentic-search) – Multi-step retrieval (`search`, `open`, `navigate`, `read`, `grep`) over Libraries and Search Toolkit indexes.
- 🧠 [API Examples](https://docs.mistral.ai/api/) – Complete API reference with examples.

### Community Examples

- 🌍 [LangGraph](https://github.com/langchain-ai/langgraph) ⭐ 46k+ – Stateful multi-agent and workflow examples with Mistral.

## Tutorials & Guides

### Getting Started

- 🧠 [Mistral Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request) – Official quickstarts (first API request, function calling, structured output, images, embeddings, batch jobs).
- 🧠 [Model Selection Guide](https://docs.mistral.ai/models) – Choosing the right model, with the current lineup and lifecycle status.
- 🌍 [Run Mistral Locally](https://ollama.com/library/mistral) – Ollama setup guide.

### Fine-Tuning Tutorials

- 🌍 [Axolotl Mistral Examples](https://github.com/axolotl-ai-cloud/axolotl/tree/main/examples/mistral) – Config examples.
- 🧠 [Mistral Fine-Tuning API](https://docs.mistral.ai/resources/deprecated/finetuning) – ⚠️ Deprecated, no longer actively supported – use the [fine-tuning frameworks](#fine-tuning-frameworks) above or [Forge](https://mistral.ai/products/forge/) for enterprise training.
- 🌍 [QLoRA Guide](https://huggingface.co/blog/4bit-transformers-bitsandbytes) – 4-bit fine-tuning.
- 🌍 [Unsloth Tutorials](https://github.com/unslothai/notebooks) ⭐ 5k+ – Official Unsloth fine-tuning notebooks, including Mistral-family examples.

### RAG & Applications

- 🌍 [LangChain + Mistral](https://docs.langchain.com/oss/python/integrations/chat/mistralai) – LangChain integration.
- 🌍 [LlamaIndex + Mistral](https://developers.llamaindex.ai/python/framework/integrations/llm/mistralai/) – RAG with LlamaIndex.
- 🧠 [RAG with Mistral](https://docs.mistral.ai/studio/knowledge-rag/rag_quickstart) – Official RAG quickstart.

## Benchmarks & Evaluation

### Leaderboards

- 🌍 [Arena](https://arena.ai/) – Human preference rankings (formerly LMArena / Chatbot Arena).
- 🌍 [Artificial Analysis](https://artificialanalysis.ai/) – LLM quality and speed benchmarks.
- 🌍 [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) – Hugging Face benchmarks.

### Evaluation Frameworks

- 🌍 [HELM](https://github.com/stanford-crfm/helm) – Stanford's holistic evaluation.
- 🌍 [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) ⭐ 14k+ – EleutherAI's eval framework.
- 🌍 [OpenCompass](https://github.com/open-compass/opencompass) ⭐ 7k+ – Comprehensive LLM evaluation.

### Code Benchmarks

- 🌍 [BigCodeBench](https://github.com/bigcode-project/bigcodebench) – ⚠️ Archived, no longer maintained – use EvalPlus or HumanEval instead.
- 🌍 [EvalPlus](https://github.com/evalplus/evalplus) – Published code-evaluation suite, retained as a benchmark for reproducibility; no upstream push since 2025-10-02.
- 🌍 [HumanEval](https://github.com/openai/human-eval) – Historical code-generation benchmark accompanying the 2021 paper; retained for reproducibility.

## Research & Papers

### Mistral Technical Reports

- 🧠 [Crashtral Technical Report](https://arxiv.org/abs/2612.04257) – Foundation model for full-vehicle frontal crash simulation from finite-element meshes.
- 🧠 [Introducing Mistral 3](https://mistral.ai/news/mistral-3/) – Mistral Large 3 / Ministral 3 family announcement and benchmarks.
- 🧠 [Keyrings and TextOrca](https://mistral.ai/news/keyrings-textorca-watermark/) – Distortion-free Gumbel-max LLM watermarking and conservative p-value detection under speculative decoding.
- 🧠 [Leanstral 1.5 Blog](https://mistral.ai/news/leanstral-1-5/) – Lean 4 formal proof agent update.
- 🧠 [Mistral 5 Blog](https://mistral.ai/news/mistral-5/) – Mistral 5 Nano and Flash (NemoChonks) announcement, NVIDIA Nemotron Coalition pretraining and Mistral-reported intelligence, coding-agent and cyber-defense benchmarks.
- 🧠 [Mistral 7B](https://arxiv.org/abs/2310.06825) – Foundational 7B architecture paper.
- 🧠 [Mistral Discovery](https://mistral.ai/news/mistral-discovery/) – AI-for-science research team announcement (2026-12-22), citing quantum-matter preprints with École Polytechnique ([arXiv:2612.08449](https://arxiv.org/abs/2612.08449), [arXiv:2612.15105](https://arxiv.org/abs/2612.15105)), an ASML surrogate-modeling paper ([arXiv:2610.14687](https://arxiv.org/abs/2610.14687)), and MIT-licensed Mistral 5 math traces plus a WebGPU hydrodynamics visualizer in [mistral/mistral-5-discovery-release-20261222](https://github.com/mistral/mistral-5-discovery-release-20261222) (unverified GitHub org).
- 🧠 [Mistral Large 4 Open-Weight Release](https://mistral.ai/news/mistral-large-4-oss/) – Le Chonk weights, reasoning modes, Mistral-reported coding and cybersecurity benchmarks, and license summary.
- 🧠 [Mistral Large 4 Technical Report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf) – Pretraining on 3,840 GB200 GPUs, conversion to DeepSeek Sparse Attention, agent-built post-training environments, calibrated NVFP4 quantization (606 GB, four GB300 GPUs) and multi-teacher distillation behind the reasoning-effort modes; benchmark results are Mistral-reported.
- 🧠 [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/) – Clipstral announcement: encoder architecture split, Apache 2.0 weights and inference code, Mistral-reported retrieval and classification benchmarks, and the alphaXiv paper.
- 🧠 [Mistral Small 4 Blog](https://mistral.ai/news/mistral-small-4) – Hybrid MoE architecture announcement.
- 🧠 [Mixtral of Experts](https://arxiv.org/abs/2401.04088) – Sparse MoE architecture.
- 🧠 [Robostral Navigate Technical Report](https://arxiv.org/abs/2607.20785) – Robostral Navigate architecture and training paper.
- 🧠 [Shieldstral Technical Report](https://arxiv.org/abs/2607.25857) – Policy-adaptive multimodal safety classifier paper.
- 🧠 [Voxtral Blog](https://mistral.ai/news/voxtral/) – Real-time speech-to-text models.
- 🧠 [Voxtral Mini Technical Report](https://arxiv.org/abs/2602.11298) – Voxtral Mini 4B Realtime architecture paper.
- 🧠 [Voxtral Transcribe 3 Deep Dive](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) – Architecture, diarization metrics, context biasing and 53-language evaluation, alongside the open-source [multilingual FLEURS normalizer](https://github.com/mistral/asr-multilingual-fleurs-normalizer).

### Related Research

- 🌍 [DPO](https://arxiv.org/abs/2305.18290) – Direct Preference Optimization.
- 🌍 [LoRA](https://arxiv.org/abs/2106.09685) – Low-Rank Adaptation paper.
- 🌍 [Mixture of Experts](https://arxiv.org/abs/1701.06538) – MoE foundations.
- 🌍 [QLoRA](https://arxiv.org/abs/2305.14314) – Quantized LoRA for efficient fine-tuning.
- 🌍 [Sliding Window Attention](https://arxiv.org/abs/2004.05150) – Longformer attention mechanism.

## Talks & Media

### Official Channels

- 🧠 [Mistral AI Blog](https://mistral.ai/news/) – Official announcements.
- 🧠 [Mistral AI Discord](https://discord.gg/mistralai) – Official community server.
- 🧠 [Mistral AI Twitter/X](https://x.com/MistralAI) – Official updates.

### Video Channels

- 🌍 [AI Explained](https://www.youtube.com/@aiexplained-official) – Technical breakdowns.
- 🌍 [Hugging Face YouTube](https://www.youtube.com/@HuggingFace) – Tutorials with Mistral.

## Ecosystem & Community

Cloud catalogs vary by region, version and retirement policy. A provider listing does not guarantee availability of the latest Mistral models.

### Cloud Providers

- 🌍 [AWS Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-mistral-ai.html) – Mistral model cards in Amazon Bedrock.
- 🌍 [Google Cloud Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral) – Mistral partner models on Google Cloud (formerly Vertex AI).
- 🌍 [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure#mistral-models-sold-by-azure) – Mistral models sold directly by Azure in the Foundry catalog (formerly Azure AI Studio).
- 🌍 [Replicate](https://replicate.com/) – Run Mistral via API.
- 🌍 [Together AI](https://together.ai/) – Mistral model hosting.

### Community Hubs

- 🧠 [Hugging Face Hub](https://huggingface.co/mistralai) – Official model repository and model cards.

### Partnerships

- 🌍 [CERN AI for Science Partnership](https://home.cern/cern-and-mistral-join-forces-to-accelerate-ai-for-science/) – Statement of intent announced 2026-10-15 to build a pretrained Large Physics Model on billions of simulated LHC proton-proton collisions.
- 🧠 [European Compute Coalition](https://mistral.ai/news/regional-inference-open-models-new-compute/) – Multi-year compute capacity partnership with Amadeus, ASML, Capgemini, Caisse des Dépôts, and CMA CGM, targeting 1GW of European capacity by 2030.
- 🌍 [Microsoft Strategic Partnership](https://news.microsoft.com/source/2026/07/21/microsoft-and-mistral-expand-strategic-partnership-to-give-enterprises-and-regulated-industries-frontier-ai-they-can-control/) – Multibillion-dollar European AI infrastructure deal; Mistral Medium 3.5 and OCR 4 available in Microsoft Foundry and Copilot Studio.
- 🧠 [NVIDIA Nemotron Coalition](https://mistral.ai/news/mistral-ai-and-nvidia-partner-to-accelerate-open-frontier-models/) – Founding member of NVIDIA's open frontier model coalition, through which Mistral and NVIDIA jointly pretrained Mistral 5 Nano and Flash.
- 🌍 [TotalEnergies Reservoir AI Partnership](https://totalenergies.com/newsroom/totalenergies-annonce-un-partenariat-avec-mistral-en-vue-de-developper-des-modeles-de-frontiere-dintelligence-artificielle-dedies-a-lexploration-et-a-lingenierie-des-reservoirs-498514/?lang=eng) – Three-year joint program announced 2026-09-15, representing more than €100M of investment, to develop frontier AI models for reservoir exploration and engineering; TotalEnergies describes the resulting models as proprietary.

## Contributing

Contributions are welcome! Please read the [contribution guidelines](CONTRIBUTING.md) before submitting a pull request.

### Quick Guidelines

1. Cite primary sources and ensure every link leads to the intended resource
2. Follow the [resource format](CONTRIBUTING.md#resource-format), including alphabetical order and the optional ⭐ snapshot from 5k stars
3. Meet the [selection criteria](CONTRIBUTING.md#selection-criteria) for relevance, maintenance and adoption

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

This work is licensed under [CC0 1.0 Universal](LICENSE).
