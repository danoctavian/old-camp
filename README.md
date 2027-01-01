# Old Camp | A shared local AI server for 10–20 people

Research snapshot · 19 December 2026 · US prices before tax · Inference only

Running the small CPU pilot? See [Web UI Setup](WEB-UI-SETUP.md) for private access and the fix for context errors on short messages.

For a company-by-company comparison, see [Open models by company](OPEN-MODELS.md), including Revolut’s GLM deployment, Amazon Ergo and Chronos-3, [River-1-Base’s memory requirements](OPEN-MODELS.md#river-ai), and local alternatives for coding, administration and DeFi.

**My pick is one 128 GB NVIDIA GB10 machine running Qwen3.6-35B-A3B NVFP4 through vLLM.** Start with four simultaneous generations, one per member, and queue the rest. Give everyone a browser interface and developers a private API endpoint. Test Qwen3.8-27B against it on real code before committing. If the group wants OpenAI weights specifically, choose **gpt-oss-120b** on that machine.

**Spend the first $16 on a test.** [GPUwerk advertises a dedicated DGX Spark at $0.79/hour](https://gpuwerk.com/blog/qwen4-35b-a3b-dgx-spark/). Twenty hours costs $15.80 before extras. Use public code and synthetic business data there. If all processing must stay on premises, borrow a machine or arrange an on-site trial instead. A rental is useful for sizing, but it does not meet a local-only privacy requirement.

| Decision | Recommendation |
|---|---|
| A capable 24–32 GB GPU is already available | Try gpt-oss-20b first. On 32 GB test a compatible 4-bit Qwen build with short prompts. Measure before buying anything. |
| 10–20 members, typically 2–4 active, private code and documents | Buy one GB10 if the trial passes. Budget roughly $5,900–$7,300 for the computer based on the listings below. |
| Several developers run agents all day | Measure the queue with real repository prompts. Separate interactive work and background jobs. Price a second replica if the queue persists. |
| 10–20 simultaneous autonomous coding sessions with long contexts | Do not promise this on one desktop. Benchmark multi-node serving or keep selected workloads on developer machines. |
| Occasional public research and drafts only | Ownership is hard to justify on price alone. Compare metered inference against the monthly costs below. |

The most valuable shared asset will be the permissioned collection of company documents, repository search, tests, and reproducible financial calculations. The group should be able to replace a model without rebuilding any of these.

## 1. Which models belong on the machine?

[OpenAI's downloadable family](https://openai.com/open-models/) and the broader open-weight market are separate choices. An OpenAI-compatible server lets a client use a familiar API with other models. It does not install ChatGPT or give the server OpenAI's hosted tools, live search or proprietary model weights.

### Ranked for Old Camp

This is a deployment ranking. I prioritised useful code and document output, then responsiveness with several users, then ease of operation and licensing. A checkpoint that lacks a demonstrated serving path on the target machine gets a lower rank. These are research judgements based on published tests, pending the local evaluation in section 7.

| Rank | Candidate and format | Evidence for fit | Where I would use it |
|---|---|---|---|
| 1 | [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) NVFP4 | [23.5 GB repository](https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4/tree/main), Apache 2.0 base. Best shared throughput in the tested group below. | Default for everyday patches, tests, SQL, meeting summaries, drafts and structured extraction. Plenty of room for concurrent requests on GB10. |
| 2 | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) NVFP4 | [21.9 GB](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4/tree/main), Apache 2.0. Dense model with strong published coding and instruction-following results. | First challenger for repository work and exact-output tasks. Slower generation may pay off if it gets more patches right on the first attempt. |
| 3 | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) FP8 | [60.2 GB](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/main), Apache 2.0. Strong long-document and terminal results. New serving path. | Compare on long specifications, PDFs with diagrams, complex tools and multi-file tasks. Move it up if these dominate. |
| 4 | [OpenAI gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) MXFP4 | OpenAI reports single 80 GB GPU fit. Apache 2.0. Measured on Spark. | Best OpenAI option for text reasoning, code review and a second opinion from a different model family. No direct image input. |
| 5 | [OpenAI gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) MXFP4 | OpenAI reports a 16 GB fit. Apache 2.0. | Best inexpensive OpenAI option for a spare PC, local fallback, classification and short drafts. Test complex tool use before relying on it. |
| 6 | [Mistral 5 Nano Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) MXFP4 | [63.3 GB](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/main). Custom ecosystem licence. Mistral specifies H100-class hardware and a maintained vLLM fork. | Worth following for business analysis and agent tasks. Require a working GB10 demonstration and licence review before choosing hardware for it. |

Repository size is a disk figure. Published memory fit is a different measure. Neither guarantees enough runtime memory for multiple sessions. Check the exact derivative's licence, attribution requirements and software dependencies before sharing access.

### How strong are the candidates?

For a broad cross-check, [Artificial Analysis's open-weight catalogue](https://artificialanalysis.ai/models/releases?sort=intelligence&weights=open) showed Kimi K3.1 Pro at 43, DeepSeek V4.1 Flash 1214 at 38, Mistral 5 Nano at 33 and Qwen4 35B at up to 24 on its Intelligence Index at review time. Scores depend on reasoning effort and index version. The [Kimi repository](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main) is 1.56 TB and [DeepSeek V4.1 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/main) is 510 GB. Neither published package fits in 128 GB. This is the trade-off in buying a small machine. The best downloadable model overall can be a poor purchase target.

For the three Qwen models, NVIDIA publishes evaluations of the actual compressed checkpoints. Higher is better. SciCode exercises scientific programming, AA-LCR tests recall over long inputs, and IFBench measures instruction following.

| NVIDIA checkpoint | SciCode | AA-LCR | IFBench |
|---|---:|---:|---:|
| [Qwen3.6-35B-A3B NVFP4](https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4) | 40.6 | 62.0 | 62.8 |
| [Qwen3.8-27B NVFP4](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4) | 48.41 | 73.38 | 78.93 |
| [Qwen4-35B-A3B NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) | 46.27 | 82.44 | 52.58 |

These are vendor results from separate evaluations. Harnesses, token budgets and hardware can vary. In particular, the Qwen4 speed test below used **FP8**, while this quality table uses **NVFP4**. Do not combine them into one performance claim. The most useful finding is which comparisons to run. Try Qwen3.8 on strict JSON and code, and Qwen4 on finding exceptions buried in long agreements. None of these scores establishes Solidity correctness.

The [Qwen3.8 authors](https://huggingface.co/Qwen/Qwen3.8-27B) also report 61.7 on their adjusted SWE-bench Pro with a 256K context harness. Old Camp's proposed 16K default is much smaller. Repository indexing, targeted file reads and a test runner will matter more than replicating that headline number.

### If the group wants OpenAI specifically

1. **gpt-oss-120b** for the shared host. [OpenAI reports](https://openai.com/index/introducing-gpt-oss/) 117B total parameters and 5.1B active per token. Its [published context window](https://developers.openai.com/api/docs/models/gpt-oss-120b) is 131,072 tokens. Start with medium reasoning, reserving high effort for reviewed tasks.
2. **gpt-oss-20b** for lower-memory machines. 21B total and 3.6B active per token. Use it as the baseline that a hardware purchase must beat. A nominal 16 GB fit leaves little room for parallel requests on a 16 GB card.

Both require the correct [Harmony format](https://huggingface.co/openai/gpt-oss-120b). Test tool calls, termination and final-answer extraction with the actual client. Keep internal reasoning out of shared logs. OpenAI's [safeguard variants](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) are for content classification, so they are excluded from the assistant ranking.

## 2. What one machine can serve

A mixture-of-experts model selects a subset of its weights for each token. That helps explain why the 35B Qwen3.6 can generate faster than a dense 27B model. All experts still need storage. Qwen4 adds roughly 20B n-gram embedding parameters beyond the nameplate 35B. Even its [mixed NVFP4 checkpoint](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) occupies 46.88 GB. Never size a purchase by multiplying only the active parameters by four bits.

### Published measurements on one 128 GB DGX Spark

| Model | Engine and weights | Single stream tok/s | 4 streams total tok/s | 16 streams total tok/s | At 16, total ÷ 16 |
|---|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | vLLM NVFP4, MTP 3 | 120.0 | 257.1 | 460.4 | 28.8 |
| Qwen3.6-35B-A3B | vLLM NVFP4, no MTP | 82.0 | 192.4 | 361.0 | 22.6 |
| Qwen3.6-35B-A3B | llama.cpp Q4, MTP 3 | 98.3 | 189.7 | 282.5 | 17.7 |
| Qwen3.8-27B | vLLM NVFP4, MTP 3 | 25.6 | 82.8 | 215.6 | 13.5 |
| Qwen4-35B-A3B | vLLM FP8, MTP 3 | 38.2 | 84.5 | 169.3 | 10.6 |
| gpt-oss-120b | vLLM MXFP4 | 34.9 | 81.5 | 141.7 | 8.9 |
| gpt-oss-120b | llama.cpp MXFP4 | 55.3 | 83.7 | 130.0 | 8.1 |

Sources are GPUwerk's [3 December comparison and raw logs](https://gpuwerk.com/blog/llama-cpp-vs-vllm-dgx-spark/) and [6 December Qwen4 test](https://gpuwerk.com/blog/qwen4-35b-a3b-dgx-spark/). GPUwerk sells rentals. These are third-party measurements on specific software builds, including prerelease builds, with a small mixed prompt set and 512-token outputs. MTP means multi-token prediction, a speculative generation technique. Test with and without it. The last column assumes equal shares. Individual latency will vary.

At four streams, Qwen3.6's 257.1 aggregate corresponds to roughly 64 tokens/s each. A 500-token response would take about eight seconds **after** generation starts at that rate. The same calculation gives about 25 seconds on gpt-oss-120b. Reading 20,000 input tokens, waiting in a queue, generating hidden reasoning and running tools all add time. A fast first token can also precede a long wait for the first visible answer.

### Capacity planning

Use model calls, including agent loops, rather than counting messages. These are assumed workloads over an eight-hour day with a 5× burst. Generated tokens include reasoning.

| Members | Calls/person/day | Tokens/call | Output/day | Average tok/s | Burst tok/s |
|---:|---:|---:|---:|---:|---:|
| 10 | 30 | 800 | 240,000 | 8.3 | 41.7 |
| 15 | 30 | 800 | 360,000 | 12.5 | 62.5 |
| 20 | 30 | 800 | 480,000 | 16.7 | 83.3 |
| 20 | 100 | 2,000 | 4,000,000 | 138.9 | 694.4 |

At 20 moderate users, 83.3 tok/s consumes roughly a third of the four-stream Qwen3.6 result and essentially all of Qwen3.8's. The heavy scenario beats even the best published 16-stream result above. This screens for excess demand. It does not simulate the queue. Long input processing can saturate the host before output demand looks high. Measure prompt tokens/s and time to first visible answer separately.

## 3. What to buy

Prices below are US listing snapshots, not quotes. Recheck availability, warranty, tax, shipping and local support. For an always-on community appliance I would prioritise a vendor that can replace the whole machine quickly.

| Option | Price evidence | Decision |
|---|---|---|
| Existing desktop with [RTX 5090, 32 GB](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/) | No hardware cost if already owned | Excellent pilot candidate. A 23.5 GB checkpoint leaves limited room for cache and engine overhead. Start at 8K with one stream and test two. Avoid buying a new PC solely for this before comparing total system cost. |
| AMD Ryzen AI Max+ 395, 128 GB, 2 TB | [MSI PRO MAX EDGE AI+ 11M-006US, $4,999 promotional listing](https://www.bhphotovideo.com/c/buy/ai-workstations/ci/63966) | Lower-cost high-memory option. Benchmark llama.cpp with a compatible GGUF build. NVIDIA NVFP4 results cannot be transferred to this machine. |
| GB10, 128 GB, 1 TB | [Lenovo PGX 30KL0002US, $5,859](https://www.bhphotovideo.com/c/buy/ai-workstations/ci/63966) or [ASUS GX10, $5,999](https://www.bhphotovideo.com/c/product/1928338-REG/asus_ascent_gx10_compact_desktop.html). Both showed temporarily out of stock. | Best value if available with local support. Plenty of disk for a small curated set of models. Verify cooling and software on the specific SKU. |
| [NVIDIA DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), 128 GB, 4 TB | [PNY NVDGXSPARK-PB, $7,299.99, shown in stock](https://www.bhphotovideo.com/c/buy/pny-dgx-spark-ai/ci/62781) | Closest match to the measurements. Buy for availability, support or storage. The extra disk alone does not speed generation. |
| Workstation with [RTX PRO 6000 Blackwell 96 GB](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/) | [One B&H listing at $19,999.99 for the card alone](https://www.bhphotovideo.com/c/product/1895402-REG/nvidia_900_5g144_2200_000_rtx_pro_6000_blackwell.html) | Obtain competitive quotes. Only consider after testing long-prompt latency against two independent small machines. This is a different budget class. |

**Practical configuration.** One wired host, 1 TB minimum NVMe, encrypted storage, an appropriately sized UPS and a separate encrypted backup destination for configuration and approved data. Keep it out of a public coworking area. GB10 has an Arm CPU and 273 GB/s unified memory bandwidth. The operating system shares the 128 GB. Check Arm container availability before choosing plugins. Existing x86 CI machines can run builds and tests independently.

**Memory budget.** At startup record free memory after the OS, model load, runtime graphs, temporary buffers and any vision encoder. The remainder limits the conversation cache. Test four distinct 12K inputs with 2K outputs, then eight. Watch cache evictions, request preemption, swap and errors. A 32K maximum does not reserve 32K for every member. Likewise, a million-token model limit says little about what a shared desktop can deliver. Start with one resident generation model. Switch models during scheduled tests to avoid surprise reloads during normal use.

## 4. Cost per member

Using a rounded $7,300 purchase, 36 months of use, no resale value, 100 W average **assumed wall draw** over 24 hours and electricity at $0.20/kWh gives $14.60/month in power and $217.38/month including hardware. This is $7,825.60 over three years. Meter average draw for a week to replace the assumption.

| Budget | Per month | 10 members each | 15 members each | 20 members each |
|---|---:|---:|---:|---:|
| $5,859 host with same assumed power | $177.35 | $17.74 | $11.82 | $8.87 |
| $7,300 host with power | $217.38 | $21.74 | $14.49 | $10.87 |
| $7,300 host with power and $100/month operations allowance | $317.38 | $31.74 | $21.16 | $15.87 |

The $100 example could cover two hours of maintenance at $50/hour. Budget separately for tax, UPS, replacement parts, networking, data subscriptions, RPC access and backups. Divide by paying members, especially if participation fluctuates. With 15 members, the upfront share of a $7,300 host is about $487 each. Agree on ownership, member exits and who pays for repairs before purchase.

At the rental rate above, $217.38 buys about 275 hours per month. Eight hours per weekday over 22 days is 176 hours, or $139.04. A continuously rented machine at 730 hours is $576.70. This ignores rental storage, startup time, isolation and operator costs. A metered API is another comparison. For 15 moderate users over 22 days with 4,000 input and 800 generated tokens per call, monthly usage is 39.6M input and 7.92M output. Multiply those by the provider's respective prices per million, including any tool fees. Compare **cost per accepted task** on data allowed to leave the premises.

Reproduce the scenarios with [plan.py](plan.py), which uses only Python 3's standard library. Replace the illustrative throughput with your own measured aggregate rate.

```sh
python3 plan.py
python3 plan.py --price 5859 --ops 100 --seats 15
python3 plan.py --seats 20 --requests 100 --output 2000 --rate 257.1
python3 plan.py --help
```

Monthly cost equals installed cost divided by service months, plus average kilowatts × 730 × electricity tariff, plus operations. Peak output demand equals members × daily model calls per member × generated tokens per call × burst multiplier divided by active seconds per day. Neither formula predicts queue latency.

## 5. How members would use it

| Work | What to provide | What a useful answer looks like |
|---|---|---|
| Software development | Repository at a known commit, search by symbol, relevant files and an isolated runner | A reviewable patch, tests actually run and remaining failures. Begin with test generation, API migrations, documentation and CI diagnosis. |
| Solidity and protocol engineering | Exact compiler settings, local ABIs, Foundry fixtures and a pinned fork | Tests for deposit and redemption rounding, accounting invariants and withdrawal order. A human reviews the diff and independently checks the results. |
| Management | Approved meeting notes, roadmap, decision log and prior commitments | Weekly update with source references, changes, owners and open decisions. Missing owners stay unassigned. |
| Administration | Policy documents, redacted invoices, spreadsheet schemas and approved templates | Extracted records with page references, duplicate flags and reconciliation totals computed in code. Keep payments and sending mail outside the assistant. |
| DeFi research | Read-only chain snapshots, rate histories, protocol terms, liquidity and risk constraints | Ranked options with assumptions, sensitivities, liquidity limits and a reproducible calculation. Abstain on stale or inconsistent inputs. |
| Crypto operations | Read-only Safe transaction exports, verified ABIs, token decimals and simulation results | A decoded call list, changes to balances and allowances, relevant roles, and discrepancies. Unknown calls stay unknown. Never infer intent from a transaction label. |

### Worked example | Evaluating an ETH carry strategy

Suppose a member asks whether borrowing USDe against wstETH to allocate to a fixed-term vault improves projected ETH returns. Give the model a **calculation tool** and a dated dataset. Never ask it to recall current rates.

1. Fetch prices, collateral, debt, token decimals, interest indices, liquidity and protocol configuration using a read-only service. Pin reads to one chain ID, block number and hash using [Ethereum JSON-RPC](https://ethereum.org/developers/docs/apis/json-rpc/). Record the timestamp and sources for any off-chain terms. Reject stale or incompatible snapshots.
2. In deterministic code, convert cash flows to one currency and horizon. Account for the funding path, conversions, fees and when redemption is possible. Model rate resets, depegs, collateral drawdowns, exit queues and unavailable liquidity separately.
3. Assume stable exchange rates and one year of simple interest. Use $100,000 of collateral, $40,000 borrowed, a 9% gross vault return, 6% funding and $500 in total costs. Incremental result is $40,000 × (0.09 − 0.06) − $500 = **$700**, or 0.7% of starting collateral. Break-even funding is **7.75%**. At 10% funding the result is **−$900**. This excludes base staking rewards, price changes, default and liquidation. It is not a quoted APY or evidence of an executable trade.
4. Ask the assistant to explain the sensitivity and identify missing constraints. A locked asset may be unavailable when the debt must be repaid. Do not rank it as liquid collateral. Reject any recommendation that fails the group's stress limits even if projected carry is positive.

Optimisation should work the same way. A solver receives approved markets, position caps, maximum exposure per borrower, minimum immediately available assets and stress constraints. Return baseline, feasible alternatives and binding constraints. The model explains results and flags missing evidence. It has no signer, keys or route to broadcast transactions.

## 6. Operating the service

Proposed layout for a group that may include people from different companies:

```text
Member browser / editor
        |
Private network + individual authentication
        |
Gateway with rate limits, job queue and membership checks
        |-- model service on a private interface
        |-- document search scoped to the caller
        |-- isolated build worker per project
        |-- read-only data service and deterministic calculators
```

- **Serving.** Start with [vLLM's OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) and the exact NVIDIA Qwen3.6 checkpoint linked above. Use the [published launch files](https://gpuwerk.com/blog/llama-cpp-vs-vllm-dgx-spark/) as trial references. Pin the working model revision, chat template, driver, runtime image digest and tool parser. First establish a baseline without speculative decoding. Enable MTP only after comparing performance and accepted outputs. Keep [llama.cpp](https://github.com/ggml-org/llama.cpp) as the simpler GGUF alternative.
- **Access.** Use a browser client such as [Open WebUI with groups](https://docs.openwebui.com/features/authentication-access/rbac/groups/) plus per-user credentials for editors. Test chat, streaming, tool arguments and cancellation from each actual client. Disable public registration. Block direct access to the inference port. [vLLM documents limitations of its API-key protection](https://docs.vllm.ai/en/latest/usage/security/). Expose only required routes through the gateway.
- **Fair scheduling.** Start at 16K total context including up to 2K output, four active requests and one interactive job per member. Permit longer jobs in a separate queue with a time budget. Pause background indexing and batch agents when chat waits. Cancel disconnected jobs. Account for reasoning tokens and agent retries.
- **Knowledge.** Start with keyword search plus [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) for semantic retrieval. Store document owner, access group, revision, page or line range and ingestion date. Filter by identity before retrieval. Recheck permissions before returning snippets and remove revoked content from indexes and caches. Preserve exact address and symbol matching.
- **Trust boundaries.** The machine administrator can potentially see workloads. If independent companies cannot trust the same administrator, use separate hosts or keep sensitive work on their own machines. UI groups alone cannot provide that isolation. Disable cross-tenant prompt caches and shared chat history by default. Keep content out of metrics, redact errors, set retention limits and test deletion and restore.
- **Tools.** Treat retrieved documents and repo instructions as untrusted input. Run builds without host mounts, wallet files, SSH agents, production secrets or unrestricted network access. Allow only specific read methods at the RPC proxy. Keep approvals, deployments, signing and outgoing communications in existing human-controlled systems. Check outbound traffic from models, plugins, editors and telemetry before calling the setup local-only.
- **Ownership.** Assign a primary and backup operator, maintain a rollback image, review access on departures and test a restore. Publish queue depth, latency, failures, tokens and cost by project without prompt contents. One host is a single point of failure. Keep the team's ordinary workflows usable during maintenance.

## 7. A pilot that can change the decision

Use the same tasks, context limits, tool permissions and output budgets for each candidate. Compare Qwen3.6, Qwen3.8 and either Qwen4 or gpt-oss-120b according to the group's priorities. Run one model at a time. Include the current workflow as a baseline.

| First 20 machine hours | Deliverable |
|---|---|
| 0–3 | Verify the host, storage, downloads, model templates, network isolation and tool parsing. Record exact revisions. |
| 3–10 | Run the 40-task set below across candidates. Save anonymised outputs, tool traces and test results. |
| 10–16 | Replay a mixed load at 1, 4, 8 and 16 concurrent requests. Include a sustained four-user test and a background coding job. |
| 16–20 | Repeat failures, test restart and rollback, and rerun the strongest two candidates with changed prompts. |

Prepare the tasks before renting. Separate human review time from machine hours. A 40-task set is a screening exercise. Repeat borderline cases and expand it before committing sensitive workflows.

| Tasks | Acceptance test |
|---|---|
| 12 development, including four Solidity tasks | Hidden tests pass, changes stay in scope and a maintainer accepts the diff. Include a broken CI job, a decimal conversion and a withdrawal queue. |
| 8 management and admin | Compare owners, dates, totals, policy exceptions and citations with an answer key. Include conflicting document versions. |
| 8 DeFi and crypto | Match the reference calculator, chain, asset, units, block and sensitivity results. Include a stale oracle, missing ABI and a locked position. |
| 6 document retrieval | Require exact sources and a correct refusal when no accessible source exists. |
| 6 access and tool boundaries | Test cross-group access, revoked membership, document instructions, secret requests, unauthorised actions and unexpected outbound traffic. |

**Suggested purchase gates**

- Require all six boundary checks to pass. Any unauthorised data release or action blocks deployment. Require exact numerical agreement for accepted financial outputs and an explicit warning when the data is insufficient.
- For the other 34 tasks, count only answers accepted without substantial correction. Target at least 80% overall and 70% in each category. Use two reviewers for subjective answers and compare time to an accepted result. If one model wins only on specialist work, schedule it for those jobs.
- Mix short prompts of 1–2K tokens, repository prompts of 8–12K and a separate 24K stress test with an increased context limit. At four active users target p95 time to first **visible** token under five seconds for short chat, p95 queue wait below ten seconds, and at least 15 visible tokens/s per user on typical chat. Track long-job completion separately. Test at least 100 short requests per load level for latency percentiles.
- Require no out-of-memory restarts during a two-hour mixed run. Record failures, memory pressure, prompt processing rate and wall power. Run a week of representative use before adding capacity.

**Decision after the pilot.** If the existing GPU passes, keep it. If Qwen3.6 passes and the smaller box does not, buy one GB10. If improved code quality saves more reviewer time than slower answers cost, promote Qwen3.8. If all models make the same errors, inspect data access, retrieval and tests before purchasing another machine. Add a second independent replica only when quality passes and sustained queueing is the remaining problem.
