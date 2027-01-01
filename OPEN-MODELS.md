# Open models by company | What Old Camp can actually run

19 December 2026 · Companion to the [shared inference server study](README.md) · 10–20 people, one 128 GB GB10 host, four simultaneous requests as the initial target

**Start with one general assistant and add specialist tools where they can be independently checked.** Keep Qwen3.6 as the measured baseline. The three alternatives I would test first are NVIDIA Nemotron 3.5 Bolt for tool use, Poolside Laguna XS 2.1 for software engineering and Google Gemma 4 for multimodal office work. For DeFi, Amazon Chronos-3 deserves a separate trial on historical flows. It can run without occupying the main GPU.

**Revolut and Amazon illustrate two different decisions.** Revolut has disclosed how it runs another company's coding model internally. Amazon lets you download its own coding model, but the published package is nearly five times the entire memory of this server. A smaller model from the same company can be more useful to this group.

[Revolut](#revolut) · [Amazon](#amazon) · [Local shortlist](#local-shortlist) · [Coding](#software-engineering) · [Office work](#company-management-and-administration) · [DeFi](#defi-and-crypto) · [Large models](#models-that-exceed-the-machine) · [Pilot](#what-to-test-first)

## How to read the evidence

- **Open weights** means the publisher makes trained parameters available under stated terms. Training data, software, commercial rights and redistribution rights vary. A research paper, agent interface or hosted API alone does not establish local availability.
- **GB** in the tables is the size shown in the linked repository or the named quantised file at review time. It can include extra files. Runtime memory also covers the OS, model engine, workspace, attention cache, concurrent sequences and any image processing. A file fitting on disk is the first check.
- **B / A** describes total and active billions of parameters in mixture-of-experts models. A model using 3B per token may still need tens of billions loaded. FP8, NVFP4, IQ2 and GGUF builds require different software. A Blackwell server recipe can depend on kernels unavailable on the Arm-based GB10.
- **Rank** reflects which experiment I would run next given mixed software, business and financial work. The baseline has published multi-user evidence. Other candidates need a local test unless stated otherwise. No checkpoint was downloaded or benchmarked for this guide.

## Revolut

### What its engineers actually ran

In [David Abitbol's AI Engineer talk](https://www.youtube.com/watch?v=Ok6QdZHCcI8), Revolut describes operating a self-hosted coding service for roughly 2,000 engineers. A [detailed account of the talk](https://cellcog.ai/blog/revolut-self-hosted-glm/) identifies the transition from Z.ai GLM-5.1 to GLM-5.3, a deployment of roughly 56 B200 GPUs, and continued exceptions for Claude Code and Codex. The presentation reports a roughly 90% cost reduction. That figure describes Revolut's own spend, usage and alternative providers. It cannot be applied to 15 people sharing a desktop.

| Question | Evidence | Consequence for Old Camp |
|---|---|---|
| Can we download the coding model? | Z.ai publishes [GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) under its own licence. The [repository is 756 GB](https://huggingface.co/zai-org/GLM-5.3/tree/main). | The published checkpoint needs a different infrastructure budget. |
| Does Flash solve the size problem? | [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) is MIT-licensed, multimodal, about 320B total and 18B active. Its [repository is 328 GB](https://huggingface.co/zai-org/GLM-5.3-Flash/tree/main). | Even the smaller release exceeds the host. |
| What can we try from Z.ai? | [GLM-4.7-Flash](https://huggingface.co/zai-org/GLM-4.7-Flash) is a 30B/A3B MIT release with a [62.5 GB repository](https://huggingface.co/zai-org/GLM-4.7-Flash/tree/main). | A credible local coding comparison. It is an earlier model with different capabilities. |
| Can we copy the service design? | The talk covers cost, latency and engineering outcomes. | Use a default endpoint, per-project budgets and a controlled exception process for hard tasks. Measure the time from ticket to accepted patch. |

For a small group the critical difference is utilisation. A large engineering organisation can keep many GPUs busy throughout the day. At Old Camp, one prolonged agent loop could delay every other user. Give chat priority, avoid unlimited parallel agents, and track cost per accepted change, review time and rework. Keep any external fallback explicitly opt-in for approved data.

### PRAGMA, Revolut's own financial model

[Revolut describes PRAGMA as proprietary](https://www.revolut.com/news/revolut_announces_launch_of_dedicated_ai_research_division_revolut_research/). It models patterns in financial activity for risk assessment, operations and personalisation. There is a [research paper](https://huggingface.co/papers/2604.08649). I found no publicly downloadable PRAGMA checkpoint in [Revolut's verified model catalogue](https://huggingface.co/RevolutAI/models) at review time.

The transferable idea is to model financial events directly. For a vault, a realistic first task is estimating net withdrawals over the next seven days from historical deposits, withdrawal requests, settlements and maturities. A general assistant can explain the result. It should not invent a forecast from a conversational prompt.

## Amazon

### Ergo for coding and agents

[Amazon Ergo](https://aws.amazon.com/products/ergo/) is available through Bedrock and as [downloadable weights](https://huggingface.co/Amazon-FMR/Ergo). It has 1.1 trillion parameters, 55B active per token and a one-million-token context window. AWS permits commercial use subject to the Amazon Ergo Open Weight License and acceptable use policy. Verify the terms for the deployment. The model card reports 74.2% on DeepSWE and 46.2% on Terminal-Bench 4.0. These are publisher scores on particular harnesses.

The [MXFP4 repository is 626 GB](https://huggingface.co/Amazon-FMR/Ergo/tree/main). Even an idealised four-bit representation of 1.1 trillion parameters takes about 550 GB before metadata, mixed precision and runtime overhead. Two 128 GB boxes still fall well short. A CPU host with substantial RAM could store the weights, but that says nothing about interactive performance. Exclude it from the local purchase plan. If external testing is acceptable, compare it on a public repository with the same tool budget and tests.

### Chronos-3 for forecasting

[Amazon Chronos-3](https://huggingface.co/amazon/chronos-3) is an Apache 2.0 family of probabilistic time-series models. It can use several related series, additional explanatory variables and optional text. It produces forecast quantiles. It does not answer general chat requests.

| Variant | Parameters | Published file | When to use it |
|---|---:|---:|---|
| Tiny | 25M | 49.5 MB | Low-power CPU or basic integration test |
| Mini | 46M | 92.9 MB | Forecasts on a laptop or small background worker |
| [Small](https://huggingface.co/amazon/chronos-3-small) | 156M | 311 MB | First pick for scheduled CPU jobs on a multicore machine |
| Base | 473M | 947 MB | GPU comparison if Small misses important patterns |
| Large | 1.5B | 3.02 GB | Test only if accuracy improvements justify GPU time |

Start with numeric data. The optional text feature uses a separate 0.6B encoder that the [model card](https://huggingface.co/amazon/chronos-3) says downloads on first use. Stage it in advance for offline use. For admin, compare invoice receipts or support demand against last week's equivalent day. For DeFi, use the [withdrawal experiment below](#defi-and-crypto). Neither application needs a trillion-parameter coding model.

## Local shortlist

Ranked by value of trying each option on the shared machine. A slot in this table means the model is a plausible candidate, not that four concurrent sessions have been verified. Sizes link to publisher files where available.

| Priority | Publisher and checkpoint | Size and terms | What would earn it a place |
|---:|---|---|---|
| 1 | Alibaba [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | [23.5 GB NVFP4](https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4/tree/main), Apache 2.0 base | Baseline for mixed requests. A [Spark trial](https://gpuwerk.com/blog/llama-cpp-vs-vllm-dgx-spark/) measured 257.1 aggregate output tokens/s at four streams with speculative generation. Retain if alternatives save little reviewer time. |
| 2 | NVIDIA [Nemotron 3.5 Bolt 74B-A9B 24GB](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB) | [24.1 GB IQ2](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB/tree/main), OpenMDW 1.1 | Test screenshots, structured tool calls and terminal workflows. First establish that its specialised two-bit runtime works on GB10. |
| 3 | Poolside [Laguna XS 2.1](https://huggingface.co/poolside/Laguna-XS-2.1) | [66.9 GB](https://huggingface.co/poolside/Laguna-XS-2.1/tree/main), OpenMDW 1.1 | 33B/A3B coding specialist. Compare edits across files, test recovery and handling long tasks. |
| 4 | Google DeepMind [Gemma 4 26B-A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it) | [51.6 GB](https://huggingface.co/google/gemma-4-26B-A4B-it/tree/main), Apache 2.0 | Compare extraction from scanned statements, charts and policy screenshots. Test the 12B sibling for audio. |
| 5 | Alibaba [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | [21.9 GB NVFP4](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4/tree/main), Apache 2.0 base | Strong candidate for strict schemas and complex patches. Compare against its lower measured throughput in the [main study](README.md). |
| 6 | Z.ai [GLM-4.7-Flash](https://huggingface.co/zai-org/GLM-4.7-Flash) | [62.5 GB](https://huggingface.co/zai-org/GLM-4.7-Flash/tree/main), MIT | Closest practical starting point for testing the GLM family here. Score tool-call accuracy and patch quality. |
| 7 | Mistral [Devstral Small 2](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | [51.6 GB](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512/tree/main), Apache 2.0 | Established 24B coding alternative. Try a compressed build for individual developer machines. |
| 8 | OpenBMB [MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | [30 GB](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/main), Apache 2.0 | Smaller generalist to evaluate on constrained machines and background extraction jobs. |
| 9 | Meta [Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | NVFP4 and INT4 options, Apache 2.0 and published usage policy | Test image and video understanding on a product demo. Check that the selected runtime supports the visual encoder. |
| 10 | OpenAI [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | [80 GB GPU fit reported by OpenAI](https://openai.com/index/introducing-gpt-oss/), Apache 2.0 | Independent text reasoning and second reviews. Use the correct Harmony parser. The smaller 20B variant is an inexpensive fallback. |

This order adds new experiments to the [initial comparison](README.md). If only one model can be evaluated, start with the measured baseline. If only coding matters, move Poolside and Qwen3.8 ahead of the multimodal models.

### Why test NVIDIA early?

NVIDIA's [Bolt evaluation table](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB) compares the packed two-bit model with several higher-precision candidates. These are NVIDIA's reported scores. They are useful for choosing tests, with no assurance that they transfer to local business data.

| Model in NVIDIA's evaluation | Terminal-Bench 2.1 | SciCode | Tau3 Banking | WebArena vision |
|---|---:|---:|---:|---:|
| Qwen3.6 35B BF16 | 44.38 | 35.33 | 10.52 | 36.60 |
| Gemma 4 26B BF16 | 37.22 | 40.28 | 14.02 | 38.20 |
| Nemotron 3.5 Lightning 30B BF16 | 23.46 | 31.38 | 9.48 | — |
| Nemotron 3.5 Bolt IQ2 | 50.98 | 41.02 | 17.01 | 50.86 |

Bolt leads these four columns. The banking score is still only 17.01. This is a reason to require independent checks on financial actions. The packed model targets 24 GB with **one** sequence at 128K. That claim says little about four users. If the specialised runtime is troublesome, [Nemotron 3.5 Lightning](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4) offers a [21.6 GB NVFP4 package](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/tree/main) under OpenMDW 1.1. Measure the software integration cost as well as output quality.

## Software engineering

**Choose by the kind of work.** Inline completion needs low latency. An agent editing several packages needs reliable file access, a compiler and the ability to recover from failed tests. An architecture review needs citations to the correct code revision. A single benchmark rarely measures all three.

| Publisher | Additional option | Best use and constraint |
|---|---|---|
| Poolside | [Laguna S 2.1](https://huggingface.co/poolside/Laguna-S-2.1), 118B/A8B, OpenMDW 1.1 | Dedicated engineering sessions. [GPUwerk collects reports](https://gpuwerk.com/docs/models/laguna-s-2-1/) of 71–73 GB four-bit GGUF builds and roughly 13–24 tokens/s single-stream on one Spark. Schedule difficult work separately if it blocks normal chat. |
| Cohere | [North Mini Code 1.0](https://huggingface.co/CohereLabs/North-Mini-Code-1.0), 30B/A3B, [61 GB](https://huggingface.co/CohereLabs/North-Mini-Code-1.0/tree/main), Apache 2.0 | Compare against Laguna XS on tool calls and repository edits. Cohere's licence varies substantially across products. |
| Alibaba | [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next), 80B/A3B, Apache 2.0 | [159 GB original](https://huggingface.co/Qwen/Qwen3-Coder-Next/tree/main) exceeds the machine. The [Unsloth UD-Q4_K_M build](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF) is about 48.5 GB. Validate the specific derivative against regression tests. |
| Replit | [Replit Code v1.5 3B](https://huggingface.co/replit/replit-code-v1_5-3b), Apache 2.0 | Older completion baseline for individual machines. Measure suggestion acceptance and keystroke latency. An editor completion request should not wait behind a lengthy research job. |
| ChainGPT | [Solidity-LLM](https://huggingface.co/Chain-GPT/Solidity-LLM), marked MIT | Experimental Solidity-specific comparator. Its description says 2B while repository metadata shows 3B. Check the actual configuration and model provenance. A compilation rate alone gives no assurance of correct accounting. |

For a sense of the spread, [Poolside's XS comparison](https://huggingface.co/poolside/Laguna-XS-2.1) lists SWE-bench Pro scores of 47.6% for XS 2.1, 49.5% for Qwen3.6-35B and 40.2% for North Mini Code. Poolside explicitly combines published results from different sources. The [larger S 2.1 release](https://huggingface.co/poolside/Laguna-S-2.1) reports 59.4%. These figures justify testing whether the larger checkpoint saves review time. Do not equate the score difference with an increase in developer productivity.

**A useful Solidity comparison.** Freeze a small public vault repository and give each model a task involving assets with 6 and 18 decimals, directional rounding and partial withdrawal requests. Require a patch and Foundry tests. Score compilation, hidden accounting invariants, test coverage, unrelated changes, repeated tool calls and reviewer minutes. Supply the same compiler, dependencies, file search and token limit. Keep the runner isolated from deployment credentials.

## Company management and administration

A small model with the correct documents often has a decisive advantage over a larger model missing the latest policy or invoice. Separate capture, retrieval, generation and verification so that incorrect amounts can be traced to a specific step.

| Stage | Downloadable model | First experiment |
|---|---|---|
| Meeting capture | OpenAI [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo), MIT | Transcribe authorised calls locally. Check project names, speaker attribution and numbers separately. Ask the assistant to distinguish decisions from proposals. |
| Scans and receipts | Baidu/PaddlePaddle [PaddleOCR-VL-1.5](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5), 0.9B, Apache 2.0. Compare [DeepSeek-OCR-2](https://huggingface.co/deepseek-ai/DeepSeek-OCR-2), Apache 2.0 | Extract page layout and tables. Compare invoice number, decimal separator, currency, due date and total against a manually checked set. Keep page references. |
| Document search | Perplexity [pplx-embed-v2-context-0.6b](https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b), MIT. Compare Alibaba [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), Apache 2.0 | Perplexity supports contextual chunks and visual documents. Compare retrieval of the right page among similar policies. Rebuild the index when changing embedding models. Filter by access group before searching. |
| Classification and structured extraction | IBM [Granite 4.2 3B](https://huggingface.co/ibm-granite/granite-4.2-3b), [7.33 GB](https://huggingface.co/ibm-granite/granite-4.2-3b/tree/main), Apache 2.0. Microsoft [Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct), [7.69 GB](https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/main), MIT | Route tickets and extract owner, deadline and status into a schema. Validate all records in code. Keep only the smaller model that meets the accuracy target. |
| Mixed audio, screenshots and text | Google [Gemma 4 E4B](https://huggingface.co/google/gemma-4-E4B-it) and [12B](https://huggingface.co/google/gemma-4-12B-it), [16 GB](https://huggingface.co/google/gemma-4-E4B-it/tree/main) and [24 GB](https://huggingface.co/google/gemma-4-12B-it/tree/main), Apache 2.0 | Try explaining an expense report or screenshot alongside a spoken question. These sizes support audio input. The 26B/A4B release does not. Verify client support. |
| Longer business workflows | IBM [Granite 4.0 H Small](https://huggingface.co/ibm-granite/granite-4.0-h-small), 32B/A9B, [64.4 GB](https://huggingface.co/ibm-granite/granite-4.0-h-small/tree/main), Apache 2.0. Arcee [Trinity Mini](https://huggingface.co/arcee-ai/Trinity-Mini), 26B/A3B, [52.3 GB](https://huggingface.co/arcee-ai/Trinity-Mini/tree/main), OpenMDW 1.1 | Compare multi-step work such as matching procurement requests to policy and producing review packets. Include a document with contradictory approval limits. |

### Other releases worth knowing

- **Cohere Labs** publishes [Tiny Aya Global](https://huggingface.co/CohereLabs/tiny-aya-global) and [Command A Translate](https://huggingface.co/CohereLabs/command-a-translate-08-2025) under CC BY-NC 4.0 with additional use conditions. Exclude these from the company workflow by default. North Mini Code has different terms.
- **Ai2** offers [Olmo 3 7B Instruct](https://huggingface.co/allenai/Olmo-3-7B-Instruct), Apache 2.0, with research and education as stated intended uses. Useful for a group that wants to study model development or reproduce experiments.
- **Liquid AI** offers [LFM2.5 1.2B Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) under LFM 1.0. Consider it for simple local device tasks after reviewing the licence. **Tencent** offers [Hunyuan 7B Instruct](https://huggingface.co/tencent/Hunyuan-7B-Instruct) for another small-model comparison. Check the linked project terms before organisational use.
- **Meta** still offers [Llama 3.3 70B](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) under a Llama community licence. [GPUwerk reports 6 tokens/s](https://gpuwerk.com/docs/benchmarks/) on a Spark in its tested setup. Keep it as a legacy compatibility option when an existing application depends on it.
- **Mistral** also offers [Mistral 5 Nano Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview), a [63.3 GB](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/main) MXFP4 checkpoint under a custom ecosystem licence. The publisher describes a specialised runtime and data-centre GPU path. Require a reproducible GB10 run first.

## DeFi and crypto

### Forecasting withdrawal demand

A useful financial model should outperform a simple baseline on the group's own history. Start with **Chronos-3 Small** alongside a trailing average and a same-weekday historical quantile. The experiment can run on a CPU worker, leaving the shared GPU available.

1. **Define the target.** Forecast gross new withdrawal requests in underlying asset units over the next seven days. Separately account for already queued liabilities and known maturities. A settlement delay can make cash paid look low even when requests are surging.
2. **Construct point-in-time data.** Store chain, contract, block hash, event time, decimals and unit conversions. Deduplicate events, reconcile cancellations and distinguish internal transfers from external demand. Only use information available at the forecast timestamp.
3. **Backtest in time order.** Roll the cutoff forward weekly. Generate median and 90th-percentile forecasts at each cutoff. Keep market stress, incentives ending and large unlocks visible in the results. Use the same dates for every baseline.
4. **Score decisions.** Measure median absolute error, upper-quantile loss, how often actual requests exceed the proposed buffer, the size of shortfalls and the cost of idle assets. Check whether a nominal 90th percentile actually covers about 90% of observations. Report the sample count and stress performance.
5. **Keep a fallback.** Do not lower existing liquidity floors on sparse history or after a regime change. Run the forecast in observation mode first. A human sets liquidity policy and approves any allocation change.

If the model improves normal weeks while missing concentrated redemptions, use it for staffing or reporting only. A concentration stress scenario should still consider major depositors withdrawing together.

### Other tasks and the right tools

| Task | Model contribution | Independent check |
|---|---|---|
| Aave or Euler carry comparison | Extract rate terms, maturity, liquidity constraints and assumptions from approved sources | Code recomputes cash flows, rate sensitivities, funding changes and stressed positions at a pinned block. See the [worked example](README.md#5-how-members-would-use-it). |
| Allocation optimisation | Turn a policy document into proposed constraints and explain the solver's result | Approved solver enforces strategy and borrower caps, withdrawal liquidity and risk limits. Reconcile balances independently. |
| Safe transaction review | Explain a decoded batch, identify asset and role changes and cite source files | Decode against known ABIs, simulate independently and compare before/after balances and allowances. Unknown calls require review. Keep signing outside the assistant. |
| Vault reporting | Summarise NAV changes, yield sources, fees and exceptional events | Reconcile shares, asset rates, withdrawals and fees deterministically. Each figure must trace to a block or dated statement. |

A finance-labelled checkpoint is another comparator. [SUFE's Fin-R1](https://huggingface.co/SUFE-AIFLM-Lab/Fin-R1) is based on Qwen2.5-7B-Instruct and targets financial reasoning. I could not confirm deployment terms from the reviewed card. Hold it out of company use until those are clear. A finance benchmark does not establish access to current on-chain state.

## Models that exceed the machine

The sizes below refer to the specific published packages. Some have smaller derivatives or could run with substantial offload. Those configurations need separate evidence for both accuracy and latency. They do not form the basis of the purchase recommendation.

| Company | Release | Published package or scale | Relevance |
|---|---|---|---|
| MiniMax | [M3.1 Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [252 GB](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/tree/main), MiniMax Community | 428B total, 23B active. Candidate for complex automation comparisons on larger hosts. |
| Xiaomi | [MiMo V2 Flash](https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash) | [313 GB](https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash/tree/main), MIT | 309B total, 15B active. Agent and reasoning comparison. |
| Z.ai | [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) and [GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) | [328 GB](https://huggingface.co/zai-org/GLM-5.3-Flash/tree/main) and [756 GB](https://huggingface.co/zai-org/GLM-5.3/tree/main), different licences | Reference for the Revolut case. Flash supports multimodal input. |
| Perplexity | [Hydra 1 Flash](https://huggingface.co/perplexity-ai/hydra-1-flash) | 321B, MIT. Even four bits per parameter would require about 160.5 GB before overhead. | Post-trained from GLM-5.3-Flash for research agents. Requires search tools and a separate data-access policy. The small embedding model above is immediately more practical. |
| DeepSeek | [V4.1 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) | [510 GB](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/main), MIT | General coding and reasoning reference. Its OCR models are a separate local option. |
| xAI | [Grok 2](https://huggingface.co/xai-org/grok-2) | [539 GB](https://huggingface.co/xai-org/grok-2/tree/main), Grok 2 Community | Published serving example requires eight GPUs. This release does not establish local availability of later Grok products. |
| InclusionAI | [Ling 3.2 Flash](https://huggingface.co/inclusionAI/Ling-3.2-flash) | [575 GB](https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/main), MIT | 560B total, 25B active. Multimodal engineering and document tasks. |
| Amazon | [Ergo](https://huggingface.co/Amazon-FMR/Ergo) | [626 GB](https://huggingface.co/Amazon-FMR/Ergo/tree/main), Amazon-specific | Large coding and professional-work reference. |
| Moonshot AI | [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [1.56 TB](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main), model-specific | High-end reference for long agent tasks. Outside the shared desktop budget. |
| River AI | [River-1-Base](https://huggingface.co/riverai-org/River-1-Base) | 5.32 TB, [River Open Model License](https://huggingface.co/riverai-org/River-1-Base/blob/main/LICENSE) | 2.66T total, 52.8B active per token, 1,048,576-token context. Pretrained for text and code completion without chat tuning. |

### River AI

In its [31 December 2026 announcement](https://x.com/river_ai_inc/status/2138699333369495631), River AI reports that four people completed the project in 60 days using 2,304 NVIDIA GB300 GPUs and achieved 57% model FLOPs utilisation during training. The reported 96:1 sparsity applies to routed experts. Each token selects 16 of 1,536 experts per layer.

**Why it exceeds 128 GB.** Different tokens can select different experts, so the server needs access to the full set of weights. River’s [serving notes](https://huggingface.co/riverai-org/River-1-Base#serving-notes) estimate about 1.88 TB of GPU memory for packed NVFP4/MXFP8 weights plus 469 GB of host RAM for two lookup tables. Those tables alone exceed the GB10’s entire memory before any context cache.

## What to test first

**Week one.** Run each generation model separately. Use the [same task set and privacy gates](README.md#7-a-pilot-that-can-change-the-decision) across candidates. Keep the software version, quantisation, prompt, context, reasoning budget and reviewer verdict with every result.

| Order | Experiment | Keep it if |
|---:|---|---|
| 1 | Qwen3.6 against Bolt with one and four users | Bolt reduces corrections or tool failures without breaking the chat latency target. Otherwise keep Qwen3.6. |
| 2 | Laguna XS against the winner on ten real development tickets | It saves maintainer time including failed runs, tool calls and review. If the result is close, expand the trial before adding a service. |
| 3 | Gemma 4 with raw scans versus OCR plus the default assistant | Page references and amounts are more accurate at acceptable processing cost. |
| 4 | Qwen and Perplexity embeddings over 30 known-answer questions | The correct accessible source appears in the first five results more often than with keyword search alone. Any cross-group leak disqualifies the pipeline. |
| 5 | Chronos-3 Small versus historical baselines | It reduces missed liquidity needs at comparable idle capital across multiple time periods. |

**Deployment decision.** A sensible steady state is one shared chat and coding endpoint, one document index per access boundary and a scheduled CPU forecasting job. Add a dedicated coding endpoint only if the measured reduction in review time pays for it. Keep the model revision, licence and source URL in the deployment inventory. Review third-party code and quantisations before enabling them, and keep wallet keys, production credentials and unrestricted outbound access off the inference host.
