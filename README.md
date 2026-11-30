# Awesome Mistral [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Last Updated](https://img.shields.io/github/last-commit/samouraiworld/awesome-mistral)

> A curated list of awesome resources, tools, libraries, and projects for the Mistral AI ecosystem.

An independent community directory of Mistral AI models, developer tools, research and product updates. Mistral publishes both open-weight models and proprietary services; each model has its own license and availability conditions.

Curated for AI engineers, researchers and developers. Inclusion does not imply endorsement by Mistral AI or compatibility with every Mistral model.

**Last editorial review: 2026-11-30.** Reviewed weekly; see the [audit and sources](audits/2026-11-30.md), [maintenance process](MAINTENANCE.md), and [security policy](SECURITY.md). Star counts are rounded down snapshots from that review, not quality scores.

**Legend:**

- 🧠 Official Mistral AI
- 🌍 Community project
- 🧪 Experimental

---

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

---

## Latest Updates

Dates below are publication or availability dates, not the date this list was edited. Older announcements remain in the topic sections. Review [Mistral News](https://mistral.ai/news/) and the [product release notes](https://docs.mistral.ai/resources/release-notes) — the former API changelog page now redirects there — for the complete history.

- **2026-11-30 · [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/)** – Mistral releases Clipstral, a 1.24B-parameter open-weight dual encoder that embeds images, 16-frame video clips and multilingual text of any length into one shared 1,024-dimensional space, at native image resolution and aspect ratio (stable from 224 to 1036 px). The weights, tokenizer, image processor and inference code are on [Hugging Face](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) under Apache 2.0, with a Gradio demo and example notebook in [mistral/mistral-multimodal-embed](https://github.com/mistral/mistral-multimodal-embed) and a paper on alphaXiv; the [model card](https://docs.mistral.ai/models/mistral-multimodal-embed) lists the API as GA (v1.0), and the [pricing page](https://docs.mistral.ai/inference/pricing) had no Clipstral row as of 2026-11-30. Benchmark numbers are Mistral-reported.
- **2026-11-30 · [Codestral 25.08 deprecation](https://docs.mistral.ai/models/codestral-25-08)** – The catalog deprecates Codestral (`codestral-2508`, `codestral-latest`) on 2026-11-30 with a published API retirement date of **2026-12-31**; the card names no replacement. Codestral 24.05 (`codestral-2405`) was already retired on 2025-06-16.
- **2026-11-24 · [Mistral CLI 0.21.0](https://github.com/mistralai/cli/releases/tag/cli/v0.21.0)** – Breaking: `mistral apps init` refuses a registry URL carrying a query string or fragment instead of writing it into the app's `bunfig.toml`; `mistral skills`/`prompts pull` and `diff` gain `--json`/`--plain`; `mistral deploy --from-disk` also deploys worker-only projects as standalone workflows; and long-running `mistral apps` commands renew an expired `mistral login` session instead of failing with `401: Invalid API Key`. [0.20.0](https://github.com/mistralai/cli/releases/tag/cli/v0.20.0) (2026-11-19) is breaking for `mistral agents init`, which now forwards to the Agents SDK to scaffold a standalone agent project, and adds `mistral agents dev`. [0.19.0](https://github.com/mistralai/cli/releases/tag/cli/v0.19.0) (2026-11-19) replaces `mistral evals judge` with `mistral evals scorer` (judges are now versioned, non-deletable scorers), adds `mistral init --workspace`, `mistral ocr process`, and gives on-premises installs `mistral evals` and `mistral observability` without editing `config.json`. [0.20.1](https://github.com/mistralai/cli/releases/tag/cli/v0.20.1) (2026-11-20) makes `mistral evals exec` exit 1 when every record of a run failed and lists creation times in local time.
- **2026-11-24 · [Vibe 3.1.5](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.5)** – Adds a cross-folder sessions page (`/sessions`, also on `←` on an empty prompt), `/cd` to move a session between folders, a plan-aware model picker behind `enable_model_catalog` (renamed from `experimental_enable_model_catalog`), and experimental remote plugins (`experimental_enable_remote_plugins`). [3.1.4](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.4) (2026-11-20) splits approval policies from agents (`--approval-policy`, `default_approval_policy`), replaces the goal/todo lines with a status rail, runs local sessions on the Session API engine by default (`experimental_local_runtime_session_api = false` opts out), and ships a desktop app. [3.1.3](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.3) (2026-11-18) makes Mistral Large 4 the default model and adds `/goal`, the `/loop` manager, and `pre_llm`/`post_llm` hooks. Python 3.12+ is still required.
- **2026-11-24 · [Python SDK 3.9.0](https://github.com/mistralai/client-python/releases/tag/v3.9.0)** – [3.8.0](https://github.com/mistralai/client-python/releases/tag/v3.8.0) (2026-11-18) is breaking: legacy observability judges are migrated to scorers and `client.beta.observability.judges` is removed — older SDK versions calling the judge endpoints get `410 Gone` with `JUDGE_WRITES_FROZEN` — and voice-agent `filler` fields change type. 3.9.0 removes 122 beta types, moves `beta.context.search_indexes` to `SearchIndexes`, adds `workflows.deployments.create_deployment_archive()`, and lets `embeddings.create()` accept image and audio inputs alongside text. The TypeScript SDK has no release after [3.5.0](https://github.com/mistralai/client-ts/releases/tag/v3.5.0) (2026-11-01).
- **2026-11-12 · [Mistral CLI 0.18.1](https://github.com/mistralai/cli/releases/tag/cli/v0.18.1)** – Fixes macOS 27, where `mistral` exited at once with no output (exit code 137): the macOS binaries now carry a valid code signature; if an installed copy still fails, re-run the install command. [0.18.0](https://github.com/mistralai/cli/releases/tag/cli/v0.18.0) (2026-11-10) renews an expired `mistral login` session instead of failing with `401: Invalid API Key` and adds `mistral context show --json`. [0.17.0](https://github.com/mistralai/cli/releases/tag/cli/v0.17.0) (2026-11-04) adds `mistral agents init` for Agents SDK projects and refuses `mistral login --device`; use `mistral login --api-key` on a machine without a browser. Agents inside apps sit behind the `mistral_cli_agents` flag.
- **2026-11-10 · [Vibe 3.1.2](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.2)** – Adds `disabled_plugins`/`enabled_plugins` and a `/skills` manager. [3.1.1](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.1) (2026-11-09) removes and changes behavior: `/teleport`, the `&` prompt prefix, `/remote-project` and `--teleport` (now an error) are removed; `--yolo`/`--auto-approve` on a new session now starts the `auto-approve` agent; plugin skills are named after the plugin (`my-plugin:review`), so custom agents that name them as `my_plugin:*` must be updated; and PR/MR monitoring is on by default (`enable_pr_monitoring = false` turns it off). It also adds `pre_agent`, `notification`, `session_start` and `session_end` hooks and a `/vibe:import` skill for setups from other coding agents. [3.1.0](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.0) (2026-11-04) adds `/context`, replaces the `smart_approve_default` setting with `default_agent = "smart-approve"` and moves voice recording to `Ctrl+T`. Python 3.12+ is still required.
- **2026-11-05 · [Mistral Large 4 GA](https://docs.mistral.ai/models/mistral-large-4-0)** – The model card, dated 2026-11-05, lists Large 4 as GA, and `mistral-large-latest` now appears on the Large 4 card instead of the deprecated Large 3 card. Prices are unchanged. The [release notes](https://docs.mistral.ai/resources/release-notes) had no entry for either change as of 2026-11-17; a later-added 2026-10-29 entry confirms that `reasoning_effort="none"` returns HTTP 400 and that omitting it means `high`.
- **2026-11-05 · [Studio: managed agents, workflows and apps](https://mistral.ai/news/build-with-studio/)** – Mistral expands Studio for enterprise agents, workflows and apps, deployable in Mistral's cloud, a customer VPC or on premises. The [release notes](https://docs.mistral.ai/resources/release-notes) list public previews of [Managed Agents](https://docs.mistral.ai/studio/agents/overview) (the Python Agents SDK `mistralai-agents`, run in-process, self-hosted with `agents serve` or Mistral-managed with `agents deploy`, with durable execution and approvals), a workflow builder in Vibe, the `mistral apps` CLI, offline and online evaluations with managed datasets, webhooks and triggers, tracing for managed agents, and the managed search index; HTTP API connectors are a private preview. The release notes now date the managed search index to 2026-11-05; the previous review recorded it as 2026-10-30.
- **2026-11-02 · [Mistral CLI 0.16.0](https://github.com/mistralai/cli/releases/tag/cli/v0.16.0)** – Workflow project setup asks for the API key, checks it and saves it to the project's `.env`; `mistral apps registry` moves behind its own `mistral_cli_apps_registry` feature flag. [0.15.0](https://github.com/mistralai/cli/releases/tag/cli/v0.15.0) (2026-10-29) is breaking: `mistral login` no longer falls back to a plain-text credentials file without an OS keychain (`--insecure-storage` or `MISTRAL_API_KEY` instead), and non-interactive `mistral apps registry update` now requires `--yes`.
- **2026-11-01 · [Python SDK 3.7.0](https://github.com/mistralai/client-python/releases/tag/v3.7.0) / [TypeScript SDK 3.5.0](https://github.com/mistralai/client-ts/releases/tag/v3.5.0)** – Breaking voice changes (`slug` removed from voice creation, `gender` now typed on create and update). The beta managed-index operations (`rag.managed_indexes`, TypeScript `rag.managedIndexes`) are removed in favor of `beta.context.search_indexes` (`searchIndexes`). Read the generated breaking-change lists before upgrading.
- **2026-10-31 · [Model deprecations](https://docs.mistral.ai/models)** – The model catalog deprecates Mistral Large 3 (`mistral-large-2512`) and Medium 3.5 (`mistral-medium-3-5`) in favor of Mistral Large 4, and Voxtral TTS (`voxtral-mini-tts-2603`), Mini Transcribe 2 (`voxtral-mini-2602`) and Mini Transcribe Realtime (`voxtral-mini-transcribe-realtime-2602`) in favor of their Voxtral 3 counterparts. All five have a published API retirement date of **2027-04-30**; downloadable weights, where they exist (all but Mini Transcribe 2), are unaffected. At deprecation the cards still listed `mistral-large-latest`, `mistral-medium-latest`, `voxtral-mini-latest` and `voxtral-mini-realtime-latest`; `mistral-large-latest` moved to Large 4 on 2026-11-05, and the other three were still on deprecated cards on 2026-11-30. Pin fixed IDs such as `mistral-large-4` to migrate. The [release notes](https://docs.mistral.ai/resources/release-notes) had no matching entry as of 2026-11-17.
- **2026-10-30 · [Vibe 3.0.4](https://github.com/mistralai/mistral-vibe/releases/tag/v3.0.4)** – Breaking: Vibe no longer loads custom Python tools from `~/.vibe/tools/` or `.vibe/tools/` (migrate them to skills), removes the `tool_paths` setting, and ignores the connect/write/pool timeout settings in favor of `api_timeout`. Adds `/release-notes`, `vibe -p --model` and output-token caps for agent and compaction requests.
- **2026-10-29 · [Mistral Large 4 open weights](https://mistral.ai/news/mistral-large-4-oss/)** – Mistral releases [the weights](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) of an improved Large 4 ("Le Chonk"), plus an [NVFP4 checkpoint](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4) for Blackwell GPUs, under the [Mistral Ecosystem Open-Weight License](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE): a modified MIT license requiring a separate commercial license for Model-as-a-Service businesses. The API price drops to $0.70/M input, $0.07/M cached input and $2.10/M output tokens, and three reasoning modes are available (low, medium, high by default); low replaces the former none mode. The API card then still listed a public preview; it lists GA from 2026-11-05.
- **2026-10-28 · [DeepSeek V4.1 Flash 1017](https://docs.mistral.ai/models/deepseek-v4-flash-1017)** – Third-party model hosted unmodified by Mistral (`deepseek-v4-1-flash-1017`, public preview, MIT, text and image input, 1M context, 128k max output); $0.30/M input, $0.007/M cached input and $1.20/M output tokens. This is a DeepSeek model, not a Mistral model.
- **2026-10-27 · [Mistral CLI 0.14.0](https://github.com/mistralai/cli/releases/tag/cli/v0.14.0)** – Capability publishing refuses folders containing `.env` files (example/sample/template files remain allowed). Scaffolding now uses the configured Git author identity; deployment commits honor a configured signing key. Intervening releases add managed capabilities, deployment logs, `mistral upgrade`, and new registry authentication rules; some commands require organization feature flags.
- **2026-10-26 · [Vibe 3.0.3](https://github.com/mistralai/mistral-vibe/releases/tag/v3.0.3)** – Adds live skill reload, `outside_workdir = "deny"`, strict config validation and more consistent shell path approval. Breaking changes include rejecting `auto_compact_threshold = 0`, requiring token-usage data from third-party model servers, and stricter shell timeout validation. Read the release notes before upgrading.
- **2026-10-22 · [Z.ai GLM 5.3 Flash](https://docs.mistral.ai/models/zai-glm-5-3-flash)** – Third-party multimodal MoE hosted unmodified by Mistral (`zai-glm-5-3-flash`, GA, 320B total / 18B active, 1M context); $0.15/M input, $0.03/M cached input and $0.50/M output tokens. This is a Z.ai model.
- **2026-10-21 · [Mistral × NVIDIA engineering collaboration](https://mistral.ai/news/mistral-nvidia-ai-for-industrial-engineering/)** – Plans to combine Mistral models and physics pipelines with CUDA-X, Warp and Omniverse, and develop public datasets and benchmarks for physics, CAE and EDA workflows. The announcement describes planned work.
- **2026-10-20 · [Voxtral 3 and Voice Agents](https://mistral.ai/news/voxtral-3/)** – Four proprietary audio models enter public preview: Mini and Small Transcribe 3, Mini Transcribe Realtime 3 and TTS 3. The Voice Agents SDK connects transcription, a language model, tools and speech in a real-time pipeline; telephony requires enterprise access at launch. See the audio model cards below for fixed IDs and prices.
- **2026-10-19 · [Vibe 3.0.0](https://github.com/mistralai/mistral-vibe/releases/tag/v3.0.0)** – Requires Python 3.14 or newer (relaxed to 3.12+ in 3.0.1) and applies stricter HTTPS certificate validation. Adds admin control of MCP access and a Rust headless mode with explicit run limits and JSON outcome reporting. Some legacy configuration fields are accepted but no longer used.
- **2026-10-15 · [Timestral](https://mistral.ai/news/timestral/)** – Open-weight time-series forecasting family (5M, 28M, 123M and 209M, Modified MIT) with 32,768 historical timesteps, past-only and known-future covariates, and probabilistic outputs. Runs on CPU or GPU; its context unit is timesteps, not text tokens.
- **2026-10-14 · [Secrets Manager and Workflow Visualizer](https://docs.mistral.ai/resources/release-notes)** – Studio public previews: workspace-scoped, versioned and audited secrets injected into managed deployments, and a read-only graph of each Workflow's activities generated from its code.
- **2026-10-09 · [Python SDK 3.2.0](https://github.com/mistralai/client-python/releases/tag/v3.2.0) / [TypeScript SDK 3.0.0](https://github.com/mistralai/client-ts/releases/tag/v3.0.0)** – Further workflow and beta API migration changes. Python 3.1.0 changes the workflow run types; 3.2.0 removes beta pipeline-config operations and makes service-account `role_ids` required. Review both SDK release notes, including TypeScript's major-version compatibility changes.
- **2026-10-09 · [Managed Deployments](https://docs.mistral.ai/resources/release-notes)** – Studio public preview of hosted Workflow workers with lifecycle controls and build/runtime logs. Requires a paid plan and is subject to quotas; workers authenticate through service accounts.
- **2026-10-06 · [Mistral Large 4](https://mistral.ai/news/mistral-large-4/)** – Multimodal public-preview API (`mistral-large-4`, 1M context). The model card lists 1.05T total / 52B active parameters. Weights followed on 2026-10-29 (see above).
- **2026-10-06 · [Vibe 2.26.0](https://github.com/mistralai/mistral-vibe/releases/tag/v2.26.0)** – Vibe now always runs on the Unified Harness and exits with an error instead of silently falling back to the legacy engine when its runtime is missing. The `~/.vibe/.env` API-key fallback is now created owner-only (`0600`); keys saved there by earlier versions may still be readable by other local accounts. The Rust CLI (selected with `VIBE_CLI`) gains first-run onboarding, `/teleport` to Vibe Code Web, `/voice` and `/loop`, and now sends client usage telemetry; `enable_telemetry = false` in `config.toml` turns telemetry off.
- **2026-09-29 · [Model deprecations and GLM 5.3 GA](https://docs.mistral.ai/resources/release-notes)** – OCR 4.0 (`mistral-ocr-4-0`) and Leanstral 1.5 (`labs-leanstral-1-5`) were deprecated with retirement on 2026-09-30; OCR 4.1 (`mistral-ocr-4-1` or `mistral-ocr-latest`) replaces OCR 4.0 at the same price. The third-party Z.ai GLM 5.3 (`zai-glm-5-3`) is now generally available, and GLM 5.2 (`zai-glm-5-2`) is deprecated with retirement on 2026-10-31.
- **2026-09-28 · [Mistral opens a Munich hub](https://mistral.ai/news/hallo-deutschland/)** – German hub for physics and industrial AI, built around more than 30 physicists, researchers and engineers from the acquired Emmi AI. Mistral names work with BMW on crash simulation, with Siemens Energy on industrial applications, and a Technical University of Munich research partnership on automotive aerodynamics.
- **2026-09-28 · [Python SDK 3.0.0](https://github.com/mistralai/client-python/releases/tag/v3.0.0)** – Major release: the SDK moves from `httpx` to `httpx2` (custom clients must be HTTPX2 clients) and the `agents` extra to MCP 2.2. `chat` and `agents` completions no longer accept the `web_search`, `web_search_premium` and `code_interpreter` tools, which remain available through the Conversations and Agents APIs. Follow the [migration guide](https://github.com/mistralai/client-python/blob/v3.0.0/MIGRATION.md) before upgrading.
- **2026-09-26 · [Mistral CLI 0.7.0](https://github.com/mistralai/cli/releases/tag/cli/v0.7.0)** – Adds `mistral apps deploy/publish/unpublish/dev`, an `evals` command group for the offline-evaluation lifecycle, `mistral context` for organization/workspace selection, `login --api-key`, and a daily GitHub-based update check.
- **2026-09-22 · [Vibe merges Chat and Work](https://docs.mistral.ai/resources/release-notes)** – Questions and tasks now start from one Vibe experience instead of separate tabs. The same release notes add spreadsheet (Excel/CSV) support in Vibe Work, Mini App Canvas for interactive apps and dashboards, and an Agentic Knowledge Base.
- **2026-09-20 · [CVE-2026-93993](https://github.com/advisories/GHSA-92v2-hh9v-6vj5)** – High-severity Mistral Vibe remote code execution: worktree creation ran a cloned repository's git hooks (e.g. `post-checkout`) before trust validation, letting a malicious repository run shell commands as the user. Fixed in [Vibe 2.25.5](https://github.com/mistralai/mistral-vibe/releases/tag/v2.25.5) ("Worktree operations skip repository hooks", 2026-09-18); no Mistral MAI advisory number covers this CVE as of this review, so it is cited via the GitHub Advisory Database. Upgrade to 2.25.5 or later.
- **2026-09-18 · [Vibe 2.25.5](https://github.com/mistralai/mistral-vibe/releases/tag/v2.25.5)** – The Unified Harness is no longer labelled experimental (`--legacy-harness` restores the Python harness); adds skill toggles, explicit-only skills and `/loop` in the VS Code extension. Later patches through [2.25.8](https://github.com/mistralai/mistral-vibe/releases/tag/v2.25.8) (2026-09-23) are fixes and Rust CLI improvements.
- **2026-09-16 · [Mistral × Mozilla](https://mistral.ai/news/mistral-x-mozilla/)** – Firefox Smart Window (beta) now uses Mistral models. [Mozilla's announcement](https://blog.mozilla.org/en/firefox/mozilla-mistral-partnership/) names Mistral Small 4 for the US and Canada and adds French-language beta access in France; Mistral expects the UK and Germany to follow later this year and states that partners commit to zero data retention.
- **2026-09-16 · [Mistral CLI 0.6.0](https://github.com/mistralai/cli/releases/tag/cli/v0.6.0)** – Adds prerequisite-driven capability activation and `mistral apps capability list` outside an app, caches registry descriptors, and reports failed scaffolding steps as failures.
- **2026-09-15 · [Python SDK 2.10.1](https://github.com/mistralai/client-python/releases/tag/v2.10.1)** – Adds managed-index operations. Despite the patch version, it removes `JudgeDefinition.model` and `prompt`, replaces pipeline-config `definition` with `definitions`, and adds required response fields; read the breaking-change notes before upgrading.
- **2026-09-15 · [Z.ai GLM 5.3 in the catalog](https://docs.mistral.ai/models/zai-glm-5-3)** – Second third-party model hosted unmodified by Mistral (`zai-glm-5-3`, public preview, 1M context, $1.4/M input and $4.4/M output tokens); the new `zai-glm-5` and `zai-glm-latest` aliases point to it. Not a Mistral model.
- **2026-09-14 · [MAI-2026-003](https://docs.mistral.ai/resources/release-notes)** – High-severity advisory for Vibe shell permission vulnerabilities CVE-2026-87983 through CVE-2026-87988 (the advisory pages moved into the release notes; the old security-advisories URL now returns 404). CVE-2026-87983 was fixed in 2.19.1 and the others in 2.25.4; upgrade to 2.25.4 or later and restart active sessions.
- **2026-09-12 · [Vibe 2.25.4](https://github.com/mistralai/mistral-vibe/releases/tag/v2.25.4)** – Shell permission security fixes later documented in MAI-2026-003, plus fixes for connector loading and workspace roots.
- **2026-09-11 · [Mistral CLI 0.5.0](https://github.com/mistralai/cli/releases/tag/cli/v0.5.0)** – Adds trace/span/log retrieval and headless device login, strengthens OIDC validation, and requires existing Apps to migrate to descriptor v3 before capability changes.
- **2026-09-10 · [Mistral × Cloudera](https://mistral.ai/news/mistral-x-cloudera/)** – Announced integration for inference across hybrid cloud, on-premises and air-gapped environments, alongside custom model training on enterprise data. The announcement describes planned integration, not general availability.
- **2026-09-09 · [Python SDK 2.10.0](https://github.com/mistralai/client-python/releases/tag/v2.10.0) / [TypeScript SDK 2.7.0](https://github.com/mistralai/client-ts/releases/tag/v2.7.0)** – Breaking connector and observability changes, service-account APIs, and a fix for nullable transcription timestamps; inspect the migration details before upgrading.
- **2026-09-09 · [Legacy code modernization](https://mistral.ai/news/legacy-code-modernization/)** – Mistral's case study covers a 40,000-line Fortran-to-C++ migration within a 300,000-line system, using numerical parity checks, Vibe/OCR-assisted documentation and human review.
- **2026-09-08 · [Mistral raises €3B](https://mistral.ai/news/mistral-makes-sovereign-open-weight-ai-to-frontier/)** – Series D at a post-money valuation above €21B, led by Samsung Electronics with Scaleup Europe Fund (EQT) and PSG Equity; Mistral describes it as the largest equity round by a European technology company and earmarks it for frontier research, compute and international expansion.
- **2026-08-31 · [OCR 4.1 reaches general availability](https://docs.mistral.ai/resources/release-notes)** – `mistral-ocr-4-1`, first released July 16, is now GA. `mistral-ocr-latest` and `mistral-ocr-4` point to this version.
- **2026-08-24 · [Mistral × HUMAIN](https://mistral.ai/news/mistral-x-humain/)** – Announced collaboration on infrastructure, model localization and AI deployment in Saudi Arabia and the region; planned focus areas include Arabic, cybersecurity and voice.
- **2026-08-20 · [API key expiration policies](https://docs.mistral.ai/resources/release-notes)** – Public preview of organization/workspace validity limits and expiration notifications for new or rotated keys; existing keys are unaffected.
- **2026-08-20 · [Agentic Search](https://mistral.ai/news/agentic-search/)** – Retrieval tools for navigating and reading documents across sources, available through Search Toolkit, Studio and Vibe.
- **2026-08-11 · [Regional inference and European infrastructure](https://mistral.ai/news/regional-inference-open-models-new-compute/)** – Regional endpoints, Priority Tier preview, third-party model hosting and European compute commitments. The catalog now serves its first third-party model, [Z.ai GLM 5.2](https://z.ai/blog/glm-5.2) (`zai-glm-5-2`, public preview, 1M context), hosted unmodified by Mistral and not a Mistral model.
- **2026-08-04 · [Shieldstral](https://mistral.ai/news/shieldstral/)** – Open-weight safety classifier accepting policies expressed in natural language.

**Upcoming:** the [model catalog](https://docs.mistral.ai/models) schedules the API retirement of Mistral Large 3, Medium 3.5, Voxtral TTS, Voxtral Mini Transcribe 2 and Voxtral Mini Transcribe Realtime (both February 2026 versions) for **2027-04-30**. Past due: the third-party `zai-glm-5-2` passed its published retirement date of 2026-10-31, although its card still says Deprecated; use `zai-glm-5-3`. Downloadable weights and hosted API availability are separate; recheck the official schedule before migrating.

---

## Why Mistral?

Capabilities and deployment options vary by model and hosting provider:

| Aspect | What to check |
|--------|-------------------|
| **Open Weights** | Models like Mistral Large 4 (Mistral Ecosystem Open-Weight License), Medium 3.5 (Modified MIT), Large 3, Small 4, and Ministral are open-weight, enabling local deployment and full control |
| **Efficiency** | Mistral Large 4 (~1T/52B active), Small 4 (119B/6.5B active) and Large 3 (675B/41B active) use MoE parameter routing; Medium 3.5 provides high-density performance (128B; API deprecated, weights remain); Ministral 3B/8B/14B are optimized for edge |
| **European Sovereignty** | Regional inference and deployment options; verify the selected region, processing terms and service-specific controls |
| **Cost Efficiency** | Compare current API prices with the infrastructure and operating costs of self-hosting |
| **Innovation** | MoE architectures, hybrid reasoning models, formal proof agents (Leanstral), and streaming speech models |
| **Full-Stack Platform** | Forge (enterprise model training) + Mistral Compute / AI Cloud (European GPU cloud) + Studio (agents & apps) + Vibe (unified work & coding agent) |

---

## Official Mistral Resources

- 🧠 [AI Studio (la Plateforme)](https://mistral.ai/products/studio/) – Developer console featuring Workflows for production orchestration, Connectors (MCP), API keys, and model access.
- 🧠 [Mistral AI](https://mistral.ai) – Official company website with product information and announcements.
- 🧠 [Mistral AI Documentation](https://docs.mistral.ai) – Comprehensive API documentation, guides, and model specifications.
- 🧠 [Mistral AI GitHub](https://github.com/mistralai) – Official GitHub organization and public repositories.
- 🧠 [Mistral Compute (AI Cloud)](https://mistral.ai/cloud/compute/) – GPU infrastructure for training and inference; consult the product page for deployment options and access.
- 🧠 [Mistral Cookbook](https://github.com/mistralai/cookbook) – Official notebooks and examples for common use cases.
- 🧠 [Mistral Forge](https://mistral.ai/news/forge) – Enterprise platform for training frontier-grade models on proprietary data.
- 🧠 [Mistral Vibe](https://github.com/mistralai/mistral-vibe) – Native CLI coding agent with skills, subagents, hooks and pull-request tracking. Current checked release: [3.1.5](https://github.com/mistralai/mistral-vibe/releases/tag/v3.1.5), requiring Python 3.12+ (3.0.0 briefly required 3.14); custom Python tools must be migrated to skills (since 3.0.4), and 3.1.1 removed `/teleport`. Historical minimum fixed version 2.25.5 addresses both [MAI-2026-003](https://docs.mistral.ai/resources/release-notes) (2.25.4) and a worktree git-hook RCE, [CVE-2026-93993](https://github.com/advisories/GHSA-92v2-hh9v-6vj5) (2.25.5).
- 🧠 [mistral-common](https://github.com/mistralai/mistral-common) – Official tokenization and pre-processing library.
- 🧠 [mistral-finetune](https://github.com/mistralai/mistral-finetune) – ⚠️ Archived, no longer maintained – use [Axolotl](https://github.com/axolotl-ai-cloud/axolotl), [Unsloth](https://github.com/unslothai/unsloth), or Hugging Face [TRL](https://github.com/huggingface/trl) instead.
- 🧠 [mistral-inference](https://github.com/mistralai/mistral-inference) ⭐ 10k+ – ⚠️ Archived, no longer maintained – use [vLLM](https://github.com/vllm-project/vllm), [mistral.rs](https://github.com/EricLBuehler/mistral.rs), or the Mistral API instead.
- 🧠 [Model Lifecycle Policy](https://docs.mistral.ai/inference/model-lifecycle) – Official Labs → Preview → GA → Deprecated → Retired policy; individual model cards carry retirement dates.
- 🧠 [NVSentinel provider for Mistral Compute](https://github.com/mistralai/nvsentinel-provider-mistral) – Apache 2.0 Kubernetes provider that lets NVIDIA NVSentinel reboot GPU nodes through the Mistral Compute API; requires an existing NVSentinel deployment and credentials.
- 🧠 [Vibe](https://mistral.ai/products/vibe/) – Mistral's unified agent (formerly le Chat) across web, mobile, CLI, and VS Code; chat and Work tasks share one experience since September 2026, alongside Vibe Code.

---

## Model Families

### Flagship Models (API)

Snapshot checked on **2026-11-30** against the [model catalog](https://docs.mistral.ai/models) and [pricing](https://docs.mistral.ai/inference/pricing). License refers to downloadable weights where available; API usage has separate service terms. Large 4's API has been GA since 2026-11-05, with released weights. Large 3 and Medium 3.5 were deprecated on 2026-10-31 with a published API retirement date of 2027-04-30, and Codestral 25.08 on 2026-11-30 with retirement on 2026-12-31; the other general-purpose rows are GA. Context is the advertised window, not a hardware requirement.

Modified MIT is revenue-restricted, unlike standard MIT: the [Medium 3.5 license](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE), [Devstral 2 license](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512/blob/main/LICENSE) and [Timestral license](https://huggingface.co/mistralai/Timestral-209M/blob/main/LICENSE) restrict rights for companies or employers whose preceding-month consolidated revenue exceeds $20M. The [Mistral Ecosystem Open-Weight License](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE) used by Large 4 is a different modification: it has no revenue threshold, but a licensee or affiliate operating a Model-as-a-Service business needs a separate commercial license before commercial use; internal use and use through Mistral's own products are exempt. Read the version-specific terms before deployment.

| Model | Context | License | Best For |
|-------|---------|---------|----------|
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

### Audio APIs (Voxtral 3)

All four models launched in public preview on 2026-10-20 and are proprietary services; their cards list no downloadable weights. Enterprise self-deployment in the announcement is separate from a public weights release. Standard prices below were checked against the [pricing page](https://docs.mistral.ai/inference/pricing).

| Model | Fixed API ID | Standard price | Purpose |
| --- | --- | --- | --- |
| [Mini Transcribe 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0) | `voxtral-mini-transcribe-3-0` | $0.0035/min | Offline transcription, timestamps and diarization; 32k context |
| [Small Transcribe 3](https://docs.mistral.ai/models/voxtral-small-transcribe-3-0) | `voxtral-small-transcribe-3-0` | $0.004/min | Offline transcription and diarization; 32k context |
| [Mini Transcribe Realtime 3](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0) | `voxtral-mini-transcribe-realtime-3-0` | $0.008/min | Streaming transcription, configurable latency and turn detection |
| [TTS 3](https://docs.mistral.ai/models/voxtral-mini-tts-3-0) | `voxtral-mini-tts-3-0` | $13/M characters | Streaming speech, voice cloning, 35+ languages and 50+ dialects |

The [Voice Agents SDK](https://docs.mistral.ai/studio/audio/voice-agents/overview) combines audio, a language model and tool calls for browser, local and telephony applications. Phone integrations require enterprise access at launch. Voice Agents has separate per-minute pricing; consult the pricing page before deployment. Use fixed audio IDs: the deprecated TTS card and the new TTS 3 card both still list `voxtral-mini-tts-latest`, so the documentation does not establish a consistent alias destination.

### Specialized Models

- 🧠 [Clipstral](https://docs.mistral.ai/models/mistral-multimodal-embed) – Mistral Multimodal Embed: 1.24B open-weight dual encoder mapping images, video clips and multilingual text to a shared 1,024-dimensional space; GA card (v1.0), Apache 2.0 weights, and no pricing row as of 2026-11-30.
- 🧠 [Codestral 25.08](https://docs.mistral.ai/models/codestral-25-08) – Proprietary API model for fill-in-the-middle code completion (`codestral-2508`, 128k context); no downloadable weights listed for this version. *(API deprecated 2026-11-30, published retirement 2026-12-31)*
- 🧠 [Codestral Embed](https://docs.mistral.ai/models/codestral-embed-25-05) – API embedding model for code retrieval (`codestral-embed`).
- 🧠 [Leanstral 1.5](https://huggingface.co/mistralai/Leanstral-1.5-119B-A6B) – Lean 4 formal proof agent (119B / 6.5B active, Apache 2.0). Mistral reports 587/672 solved PutnamBench problems. *(legacy – published API retirement 2026-09-30 for `labs-leanstral-1-5`; no hosted successor named)*
- 🧠 [LIDstral Arabic](https://huggingface.co/mistralai/LIDstral-Arabic) – Apache 2.0 text language/dialect classifier for Arabic script, using fastText, an MLP stacker and calibrated probabilities across 51 classes; includes non-Arabic languages that share the script.
- 🧠 [Mistral Embed](https://docs.mistral.ai/models/mistral-embed-23-12) – API embedding model for text retrieval (`mistral-embed`).
- 🧠 [Mistral Moderation 2](https://docs.mistral.ai/models/mistral-moderation-26-03) – Content moderation with 128k context and jailbreaking, dangerous, and criminal detection (API `mistral-moderation-2603`, free).
- 🧠 [Mistral OCR 4.1](https://mistral.ai/news/ocr-4/) – Document intelligence with bounding boxes, block classification, and page/block/word-level confidence scores across 170 languages (API `mistral-ocr-4-1`; `mistral-ocr-latest` and `mistral-ocr-4` alias to it; $4/1k pages, $2 with Batch API).
- 🧠 [Shieldstral](https://huggingface.co/mistralai/Shieldstral-1.0-3B) – Policy-adaptive multimodal safety classifier (3.8B total, Apache 2.0): accepts plain-language moderation policies at inference time, no retraining required.

#### Robotics (Robostral)

- 🧠 [Robostral Navigate](https://mistral.ai/news/robostral-navigate/) – Embodied navigation model (8B) using a single RGB camera for wheeled, legged, and flying robots; Mistral reports 76.6% success on unseen R2R-CE environments (proprietary, enterprise access).

---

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

---

## SDKs & APIs

### Official SDKs

Checked releases: [Python v3.9.0](https://github.com/mistralai/client-python/releases/tag/v3.9.0) (2026-11-24) and [TypeScript v3.5.0](https://github.com/mistralai/client-ts/releases/tag/v3.5.0) (2026-11-01). Python 3.8.0 (2026-11-18) migrates legacy judges to scorers and removes `client.beta.observability.judges` (`410 Gone` with `JUDGE_WRITES_FROZEN` for older SDKs), and 3.9.0 trims 122 beta types while adding image and audio inputs to `embeddings.create()`; the TypeScript SDK is unchanged since 3.5.0. Python 2.10.0 and TypeScript 2.7.0 remove legacy observability operations and change connector request types; TypeScript connector creation now requires an explicit `protocol`. Python 2.10.1 adds further breaking changes to judge and pipeline-config models. Python 3.0.0 switches to `httpx2` and removes built-in tools from chat and agents completions; follow its [migration guide](https://github.com/mistralai/client-python/blob/v3.0.0/MIGRATION.md). Python 3.1.0 changes workflow run types; 3.2.0 removes beta pipeline-config operations and makes service-account `role_ids` required. TypeScript 3.0.0 changes workflow and beta surfaces as well as exported types. Python 3.7.0 and TypeScript 3.5.0 change voice creation and update (`slug` removed, typed `gender`) and replace beta managed-index operations with `beta.context.search_indexes`. Review the release notes and migration guide before upgrading.

**Security:** [MAI-2026-002](https://docs.mistral.ai/resources/release-notes) documents compromised SDK releases from May 2026, including Python `mistralai` 2.4.6 and npm `@mistralai/mistralai` 2.2.2–2.2.4. Consult the advisory for the full affected-package list and remediation; these releases are not recommended.

- 🧠 [client-python](https://github.com/mistralai/client-python) – Official Python client library.
- 🧠 [client-ts](https://github.com/mistralai/client-ts) – Official TypeScript/JavaScript client library.

### Community SDKs

- 🌍 [@ai-sdk/mistral](https://ai-sdk.dev/providers/ai-sdk-providers/mistral) – Vercel AI SDK provider.
- 🌍 [@langchain/mistralai](https://docs.langchain.com/oss/javascript/integrations/chat/mistral) – LangChain.js integration.
- 🌍 [mistral.rs](https://github.com/EricLBuehler/mistral.rs) ⭐ 7k+ – Rust inference with ISQ, LoRA, quantization.

---

## Inference & Deployment

### High-Performance Inference

- 🌍 [ExLlamaV2](https://github.com/turboderp-org/exllamav2) – ⚠️ Archived, no longer maintained – the upstream README points to [ExLlamaV3](https://github.com/turboderp-org/exllamav3) for continued development.
- 🌍 [ExLlamaV3](https://github.com/turboderp-org/exllamav3) – Successor to ExLlamaV2: EXL3 quantization (QTIP-based), tensor/expert-parallel inference, continuous batching and speculative decoding for consumer GPUs.
- 🌍 [llama.cpp](https://github.com/ggml-org/llama.cpp) ⭐ 136k+ – CPU/GPU inference with GGUF quantization.
- 🌍 [SGLang](https://github.com/sgl-project/sglang) ⭐ 39k+ – Fast serving with RadixAttention.
- 🌍 [Text Generation Inference](https://github.com/huggingface/text-generation-inference) ⭐ 10k+ – ⚠️ Archived, no longer maintained – use vLLM or SGLang instead.
- 🌍 [vLLM](https://github.com/vllm-project/vllm) ⭐ 97k+ – High-throughput with PagedAttention. Excellent Mistral support.

### Local Inference

- 🌍 [GPT4All](https://www.nomic.ai/gpt4all) – Local inference with Mistral support.
- 🌍 [Jan](https://jan.ai) – Open-source ChatGPT alternative running locally.
- 🌍 [LM Studio](https://lmstudio.ai) – Desktop GUI for local LLMs.
- 🌍 [Msty](https://msty.ai) – Desktop app for running local LLMs.
- 🌍 [Ollama](https://ollama.com) ⭐ 185k+ – Simple CLI for local Mistral models.
- 🧪 [voxtral.c](https://github.com/antirez/voxtral.c) – Experimental C inference for Voxtral Mini 4B Realtime. Activity watch: last upstream push 2026-02-15; verify compatibility before use.

### Cloud & Container Deployment

- 🌍 [LocalAI](https://github.com/mudler/LocalAI) ⭐ 50k+ – OpenAI-compatible local API server.
- 🌍 [MLC LLM](https://github.com/mlc-ai/mlc-llm) ⭐ 23k+ – Universal deployment (iOS/Android); check supported model architectures before deployment.
- 🌍 [SkyPilot](https://github.com/skypilot-org/skypilot) ⭐ 10k+ – Run on any cloud with cost optimization.
- 🌍 [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) ⭐ 15k+ – NVIDIA's optimized inference engine for Mistral Large 3 and other Mistral models on NVIDIA GPUs.

---

## Fine-Tuning & Training

### Fine-Tuning Frameworks

- 🌍 [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) ⭐ 12k+ – Streamlined LoRA/QLoRA/full fine-tuning.
- 🌍 [Hugging Face PEFT](https://github.com/huggingface/peft) ⭐ 21k+ – Parameter-Efficient Fine-Tuning.
- 🌍 [Hugging Face TRL](https://github.com/huggingface/trl) ⭐ 19k+ – RLHF and DPO training.
- 🌍 [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) ⭐ 76k+ – Unified fine-tuning framework.
- 🌍 [torchtune](https://github.com/meta-pytorch/torchtune) ⭐ 5k+ – ⚠️ No longer maintained – development wound down in 2025; use Axolotl or Unsloth instead.
- 🌍 [Unsloth](https://github.com/unslothai/unsloth) ⭐ 80k+ – Fine-tuning and local inference tools; performance depends on the model and hardware.

### Training Infrastructure

- 🌍 [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) ⭐ 43k+ – Distributed training optimization.
- 🌍 [Hugging Face Accelerate](https://github.com/huggingface/accelerate) ⭐ 9k+ – Simple distributed training.

---

## Model Merging & Quantization

### Model Merging

- 🌍 [LazyMergeKit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb) – Colab notebook for easy merging.
- 🌍 [MergeKit](https://github.com/arcee-ai/mergekit) ⭐ 7k+ – Toolkit for merging LLMs (SLERP, TIES, DARE).

### Quantization Tools

- 🌍 [AutoAWQ](https://github.com/casper-hansen/AutoAWQ) – ⚠️ Archived, no longer maintained – use bitsandbytes or llama.cpp GGUF instead.
- 🌍 [AutoGPTQ](https://github.com/AutoGPTQ/AutoGPTQ) ⭐ 5k+ – ⚠️ Archived, no longer maintained – use bitsandbytes or llama.cpp GGUF instead.
- 🌍 [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) ⭐ 8k+ – 4-bit and 8-bit quantization.
- 🌍 [GGUF](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md) ⭐ 16k+ – Quantization format specification.

---

## Agents & Orchestration

### Agent Frameworks

- 🌍 [Aeon](https://github.com/aeonfun/aeon) – Autonomous agent framework that runs unattended on GitHub Actions and drives Mistral Vibe as one of six coding-agent harnesses behind a single contract, with quality scoring, persistent memory, and a self-healing loop.
- 🌍 [AutoGen](https://github.com/microsoft/autogen) ⭐ 61k+ – ⚠️ Archived according to its upstream README, with no bug or security fixes; retained only as a historical migration reference. Upstream directs users to [Microsoft Agent Framework](https://github.com/microsoft/agent-framework); verify Mistral support before migrating.
- 🌍 [CrewAI](https://github.com/crewAIInc/crewAI) ⭐ 61k+ – Multi-agent orchestration.
- 🌍 [Haystack](https://github.com/deepset-ai/haystack) ⭐ 27k+ – End-to-end NLP framework.
- 🌍 [LangChain](https://github.com/langchain-ai/langchain) ⭐ 150k+ – LLM app framework with native Mistral support.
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

---

## Tooling & Dev Experience

### IDE Extensions & Code Assistants

- 🌍 [Aider](https://github.com/Aider-AI/aider) ⭐ 50k+ – AI pair programming in terminal.
- 🌍 [Continue](https://github.com/continuedev/continue) ⭐ 36k+ – Open-source AI code assistant (VSCode/JetBrains).
- 🌍 [Tabby](https://github.com/TabbyML/tabby) ⭐ 33k+ – Self-hosted GitHub Copilot alternative.
- 🧠 [Vibe for Code](https://docs.mistral.ai/vibe/code/overview) – Mistral Vibe's coding mode for a local checkout through the CLI or VS Code, or a remote repository through Vibe Code Web; includes setup and other IDE integration guides.

### Development Tools

- 🧪 [Agent Standup](https://github.com/Atoll92/agent-standup) – VS Code extension, CLI and macOS app that visualizes local Mistral Vibe sessions as a team call. Its reader is upstream-tested on Vibe 2.26.1; Vibe 3 subagent events require support for the renamed `agents.*` tools and are not recognized by the current reader.
- 🌍 [Langfuse](https://github.com/langfuse/langfuse) ⭐ 38k+ – Open-source LLM observability.
- 🌍 [LiteLLM](https://github.com/BerriAI/litellm) ⭐ 64k+ – Unified API for 100+ LLMs.
- 🧠 [Mistral CLI](https://github.com/mistralai/cli) – Official standalone command-line releases for macOS and Linux, with installation documentation and SHA-256 checksums; this repository distributes binaries rather than source. Checked version: [0.21.0](https://github.com/mistralai/cli/releases/tag/cli/v0.21.0) (2026-11-24); 0.18.1 fixed immediate exits on macOS 27; since 0.15.0, login without an OS keychain needs `--insecure-storage` or `MISTRAL_API_KEY`. Managed capabilities, the apps registry and deployment commands may require feature flags.
- 🌍 [Phoenix](https://github.com/Arize-ai/phoenix) ⭐ 12k+ – ML observability for LLM apps.
- 🌍 [Promptfoo](https://github.com/promptfoo/promptfoo) ⭐ 27k+ – LLM evaluation and red-teaming.
- 🌍 [Weights & Biases](https://wandb.ai) – Experiment tracking with LLM support.

---

## Community Projects

### Chat Interfaces

- 🌍 [LibreChat](https://github.com/LibreChat-AI/LibreChat) ⭐ 47k+ – Multi-model chat interface.
- 🌍 [Open WebUI](https://github.com/open-webui/open-webui) ⭐ 159k+ – Self-hosted ChatGPT-like UI.

### RAG & Knowledge Management

- 🌍 [Khoj](https://github.com/khoj-ai/khoj) ⭐ 38k+ – AI second brain.
- 🌍 [LocalGPT](https://github.com/PromtEngineer/localGPT) ⭐ 22k+ – Chat with documents locally.
- 🌍 [Onyx](https://github.com/onyx-dot-app/onyx) ⭐ 33k+ – Enterprise Q&A over internal docs (formerly Danswer).
- 🌍 [PrivateGPT](https://github.com/zylon-ai/private-gpt) ⭐ 57k+ – Private document Q&A.
- 🌍 [Quivr](https://github.com/The-Vibe-Company/quivr) ⭐ 39k+ – Personal knowledge base.

### Specialized Applications

- 🌍 [Fabric](https://github.com/danielmiessler/Fabric) ⭐ 44k+ – AI augmentation framework.
- 🌍 [GPT Researcher](https://github.com/assafelovic/gpt-researcher) ⭐ 31k+ – Autonomous research agent.
- 🌍 [OpenHands](https://github.com/OpenHands/OpenHands) ⭐ 94k+ – AI software engineer (formerly OpenDevin).

---

## Demos & Examples

### Official Examples

See the [Mistral Cookbook](https://github.com/mistralai/cookbook) for notebooks covering RAG, tools, agents and embeddings.

- 🧠 [Agentic Search Guide](https://docs.mistral.ai/studio/search/agentic-search) – Multi-step retrieval (`search`, `open`, `navigate`, `read`, `grep`) over Libraries and Search Toolkit indexes.
- 🧠 [API Examples](https://docs.mistral.ai/api/) – Complete API reference with examples.

### Community Examples

- 🌍 [LangGraph](https://github.com/langchain-ai/langgraph) ⭐ 45k+ – Stateful multi-agent and workflow examples with Mistral.

---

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

---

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

---

## Research & Papers

### Mistral Technical Reports

- 🧠 [Introducing Mistral 3](https://mistral.ai/news/mistral-3/) – Mistral Large 3 / Ministral 3 family announcement and benchmarks.
- 🧠 [Leanstral 1.5 Blog](https://mistral.ai/news/leanstral-1-5/) – Lean 4 formal proof agent update.
- 🧠 [Mistral 7B](https://arxiv.org/abs/2310.06825) – Foundational 7B architecture paper.
- 🧠 [Mistral Large 4 Open-Weight Release](https://mistral.ai/news/mistral-large-4-oss/) – Le Chonk weights, reasoning modes, Mistral-reported coding and cybersecurity benchmarks, and license summary.
- 🧠 [Mistral Large 4 Technical Report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf) – Pretraining on 3,840 GB200 GPUs, conversion to DeepSeek Sparse Attention, agent-built post-training environments, calibrated NVFP4 quantization (606 GB, four GB300 GPUs) and multi-teacher distillation behind the reasoning-effort modes; benchmark results are Mistral-reported.
- 🧠 [Mistral Multimodal Embed (Clipstral)](https://mistral.ai/news/mistral-multimodal-embed/) – Clipstral announcement: encoder architecture split, Apache 2.0 weights and inference code, Mistral-reported retrieval and classification benchmarks, and the alphaXiv paper.
- 🧠 [Mistral Small 4 Blog](https://mistral.ai/news/mistral-small-4) – Hybrid MoE architecture announcement.
- 🧠 [Mixtral of Experts](https://arxiv.org/abs/2401.04088) – Sparse MoE architecture.
- 🧠 [Robostral Navigate Technical Report](https://arxiv.org/abs/2607.20785) – Robostral Navigate architecture and training paper.
- 🧠 [Shieldstral Technical Report](https://arxiv.org/abs/2607.25857) – Policy-adaptive multimodal safety classifier paper.
- 🧠 [Voxtral Blog](https://mistral.ai/news/voxtral/) – Real-time speech-to-text models.
- 🧠 [Voxtral Mini Technical Report](https://arxiv.org/abs/2602.11298) – Voxtral Mini 4B Realtime architecture paper.

### Related Research

- 🌍 [DPO](https://arxiv.org/abs/2305.18290) – Direct Preference Optimization.
- 🌍 [LoRA](https://arxiv.org/abs/2106.09685) – Low-Rank Adaptation paper.
- 🌍 [Mixture of Experts](https://arxiv.org/abs/1701.06538) – MoE foundations.
- 🌍 [QLoRA](https://arxiv.org/abs/2305.14314) – Quantized LoRA for efficient fine-tuning.
- 🌍 [Sliding Window Attention](https://arxiv.org/abs/2004.05150) – Longformer attention mechanism.

---

## Talks & Media

### Official Channels

- 🧠 [Mistral AI Blog](https://mistral.ai/news/) – Official announcements.
- 🧠 [Mistral AI Discord](https://discord.gg/mistralai) – Official community server.
- 🧠 [Mistral AI Twitter/X](https://x.com/MistralAI) – Official updates.

### Video Channels

- 🌍 [AI Explained](https://www.youtube.com/@aiexplained-official) – Technical breakdowns.
- 🌍 [Hugging Face YouTube](https://www.youtube.com/@HuggingFace) – Tutorials with Mistral.

---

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
- 🌍 [r/MistralAI](https://www.reddit.com/r/MistralAI/) – Mistral-focused subreddit.

### Partnerships

- 🧠 [European Compute Coalition](https://mistral.ai/news/regional-inference-open-models-new-compute/) – Multi-year compute capacity partnership with Amadeus, ASML, Capgemini, Caisse des Dépôts, and CMA CGM, targeting 1GW of European capacity by 2030.
- 🌍 [Microsoft Strategic Partnership](https://news.microsoft.com/source/2026/07/21/microsoft-and-mistral-expand-strategic-partnership-to-give-enterprises-and-regulated-industries-frontier-ai-they-can-control/) – Multibillion-dollar European AI infrastructure deal; Mistral Medium 3.5 and OCR 4 available in Microsoft Foundry and Copilot Studio.
- 🧠 [NVIDIA Nemotron Coalition](https://mistral.ai/news/mistral-ai-and-nvidia-partner-to-accelerate-open-frontier-models/) – Founding member of NVIDIA's open frontier model coalition, co-developing open-source models.
- 🌍 [TotalEnergies Reservoir AI Partnership](https://totalenergies.com/newsroom/totalenergies-annonce-un-partenariat-avec-mistral-en-vue-de-developper-des-modeles-de-frontiere-dintelligence-artificielle-dedies-a-lexploration-et-a-lingenierie-des-reservoirs-498514/?lang=eng) – Three-year joint program announced 2026-09-15, representing more than €100M of investment, to develop frontier AI models for reservoir exploration and engineering; TotalEnergies describes the resulting models as proprietary.

---

## Contributing

Contributions are welcome! Please read the [contribution guidelines](CONTRIBUTING.md) before submitting a pull request.

### Quick Guidelines

1. Cite primary sources and ensure every link leads to the intended resource
2. Follow the [resource format](CONTRIBUTING.md#resource-format), including alphabetical order and the optional ⭐ snapshot from 5k stars
3. Meet the [selection criteria](CONTRIBUTING.md#selection-criteria) for relevance, maintenance and adoption

---

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

This work is licensed under [CC0 1.0 Universal](LICENSE).
