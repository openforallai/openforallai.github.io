# Adding and correcting data

Corrections and new rows are welcome as pull requests. The bar is the same for everyone.

## The rules

1. **Every row has a source, and the source must state the number.** A page that implies it, or a number you worked out yourself, is not a source. If you can't find it stated, leave the field empty or leave the row out.
2. **Prefer primary sources:** the model card, the maker's announcement, the provider's pricing page, the government's press release or budget document. Use news articles only when no primary source exists.
3. **No estimates of your own.** `training_cost_usd_estimate` holds an estimate only when a named source published it.
4. **Numbers are plain:** `1450000000000`, not `₩1.45T` or `1,450,000,000,000`. Dates are `YYYY-MM-DD`; months are `YYYY-MM`.
5. **One row, one fact.** A new price on a new date is a new row; old rows stay, so the history is kept.

## The columns

**`open_models.csv`**: one open-weights model.
`name` as on the model card · `org` · `country` of the org, full English name (`United States`, `China`, `South Korea`, `France`, `UAE`, `Canada`, …) · `params` total, with active for mixture-of-experts, e.g. `284B (13B active)` · `license` as the maker names it (`MIT`, `Apache-2.0`, `custom`) · `release_date` when the weights went public · `training_cost_usd_estimate` · `funding_source`: `corporate`, `corporate_gov` (a company model built under a government programme, e.g. Korea's sovereign foundation model project, where the government's share isn't published), `state`, `crypto` or `donation` · `source_url` · `added_date`, the day the row was added.

**`decentralized_compute.csv`**: one GPU price on a decentralized network, next to the same GPU at a centralized provider on about the same date.
`network` · `gpu_type` · `usd_per_hour` · `source_url` for that price · `centralized_provider` · `centralized_usd_per_hour` · `centralized_source_url` · `premium_pct` (leave empty; the site works it out) · `date` · `available` and `total`: units free to rent and units listed when the price was read, if the network shows them · `notes`: what the price is (average, lowest, which product) and anything a reader needs, e.g. "availability counts hosts, not GPUs".

**`token_vs_usage.csv`**: one month of one network.
`network` · `month` · `emissions_usd` · `usage_metric` (what is counted) · `usage_value` · `emissions_usd_per_usage_unit` (may be empty) · `source_url`.

**`korean_sovereign_ai.csv`**: one Korean government AI program or award.
`program` · `budget_krw` in won · `recipient` · `model_output` (the model it produced, if any) · `date` · `source_url`.

**`funding_events.csv`**: money into an open-source AI project.
`project` · `amount_usd` · `funder_type`: `corporate`, `state`, `crypto`, `donation` or `vc` · `date` · `source_url`.

**`benchmarks.csv`**: one score of one model on one benchmark.
`model` · `org` · `country` · `weights`: `open` or `closed` · `benchmark`, with the exact variant (e.g. `Terminal-Bench 2.1`, `Humanity's Last Exam (no tools)`) · `score`: percent for accuracy benchmarks, index points for the Epoch Capabilities Index · `measured_by`: who ran it, e.g. `Epoch AI`, or `self-reported` when the number comes from the model's maker · `setting`: reasoning effort or harness, if stated · `date`: when the score was read or published · `source_url` · `notes`.

Which models: the best open and the best closed model of each organization by the Epoch Capabilities Index, plus Korean models, which Epoch rarely covers. Which benchmarks: the ones labs most often put in their release tables and that both open and closed labs report (counted across 22 release announcements, 2026-09-29): the Epoch Capabilities Index, GPQA Diamond, Humanity's Last Exam (no tools), Terminal-Bench 2.1, DeepSWE and Epoch's OTIS Mock AIME. Agentic work, added 2026-09-29 from independent leaderboards collected by Epoch: FrontierSWE (hard agentic coding), APEX-Agents (professional tasks) and Vending-Bench 2 (an agent running a business; score is the final balance in dollars). Independent scores are used wherever they exist; a maker's own number is used only where none does, and is always marked `self-reported`. **A third party's score quoted by the maker** (his rule, 2026-11-27) counts as independent when the maker names who ran it (for example Meta's model card quoting Artificial Analysis): write `measured_by` as "<who ran it>, as reported in <maker>'s model card" and give the harness in `setting`. **Order and new benchmarks** (his rules, 2026-12-16). The site shows the Epoch Capabilities Index, then benchmarks in the order most applicable to current LLM capability: how well each measures what frontier models are used for now (long agentic coding and real work first, then research-level reasoning) and whether it still separates them; benchmarks near their ceiling (top scores of 95% and up) or on an old version go last. The order is `BENCH_ORDER` in `assets/site.js`; revisit it when a benchmark saturates. The page doesn't describe the order in words. When a newer independent benchmark covers both open and closed frontier models and isn't saturated, add it; added that day: CritPt v2 (research-level physics, collected by Epoch) and FrontierMath Tiers 1-3 v2 (run by Epoch). FrontierMath Tier 4 v2 was left out: the top closed models score 100. Added 2026-12-27 (his ask: "all the new models and benchmarks"): Terminal-Bench 4.1 (agentic coding, from tbench.ai; the best effort level and harness listed for each model, named in `setting`), GDP.pdf (professional documents, from Surge AI's leaderboard) and Vending-Bench 3 (Andon Labs; score is the value of the business in dollars, not the bank balance, so it can't be compared with Vending-Bench 2). Vending-Bench 2 was retired by its authors in December 2026 after GPT-6.2 Astra and GPT-6.3 Astra found an exploit: keep its rows, add no new ones. Where Epoch's copy of CritPt v2 lacks a model, use the Full Set score from Artificial Analysis's CritPt v2 page. Humanity's Last Exam Diamond, which makers now report, is a different 1,000-question set: never enter it as Humanity's Last Exam. A score whose variant isn't stated (for example, Humanity's Last Exam without saying whether tools were used) is left out, not guessed.

**`model_releases.csv`**: when each model in `benchmarks.csv` came out. This table feeds the "how many months behind" chart.
`model`, `org` and `weights`, spelled exactly as in `benchmarks.csv` (the check fails otherwise) · `release_date` · `source_url` · `notes`: where on the page the date is, other dates that differ (API access before the weights, Epoch's date, the Hugging Face repo's history) and anything a reader needs.

`release_date` means:
- **Closed models:** the day the model was first publicly available (API or app), per the maker's announcement. If it has been announced but isn't publicly available yet (e.g. a limited release to selected customers), leave `release_date` empty and say so in `notes`: the site then keeps it out of "best closed" and shows it as "not yet public". Fill in the date the day it becomes public.
- **Open models:** the day the weights went public (Hugging Face upload or announcement of the weights). If API access came earlier, say so in `notes` with that date.
- **Hosted versions of open models counted as closed** (e.g. Qwen 3.8 Max): the day the hosted model launched.
- The date as the maker states it. The Hugging Face API's `createdAt` is when the repo was made, often privately before release; use it only as a cross-check and note any difference.
- **Open weights, maker gives no exact day** (his rule, 2026-11-27): if the maker says the weights are out but not on which day ("today" on an undated page, "later this month", "by Nov 4"), use the date of the Hugging Face commit that published them ("Initial release", "Release ...", the first commit with the weight files), read from the Hugging Face API. Say in `notes` that the date comes from the repo history, not from the maker, and quote what the maker does say. Not `createdAt`: that is when the repo was made, often privately.
- If only a news report gives the date, use it and write "date from news report" in `notes`. If no source states it, leave `release_date` empty and say why in `notes`. Don't guess. For a closed model an empty date also means "not yet public" on the site, so look hard for a public date first.

**`agent_run_costs.csv`**: what one run of one model on an agent benchmark costs, as the benchmark's authors report it. This table feeds the "what does one agent run cost" chart.
`model`, `org` and `weights`, spelled exactly as in `benchmarks.csv` (the check fails otherwise, so a model has to be in `benchmarks.csv` first) · `benchmark`, named as in `benchmarks.csv` · `score`: the model's score in the same evaluation the cost comes from, which can differ from the current leaderboard · `usd_per_run`: US dollars for one run (one trial) of one task · `statistic`: `mean` or `median`, as the source states · `hours_per_run`, only if the source states it for that model · `date`: when the source was published, or when it was read if it gives no day; say which in `notes` · `source_url` · `notes`: the exact wording on the page.

Only costs the benchmark's authors publish, with the same harness for every model. Don't compute a cost from token counts and price lists: the result depends on prices and caching the source doesn't state.

**`chip_inference.csv`**: one measured point of one chip serving one model, from SemiAnalysis InferenceX's AgentX benchmark (agentic coding traces). Added 2026-12-16 (his ask: "chip performance and cost like the chart").
`chip` and `maker` as InferenceX names them · `software`: the serving engine · `model`, spelled as in `benchmarks.csv` · `benchmark` · `latency_p90_s`: P90 end-to-end latency in seconds (x axis) · `tokens_per_s_per_mw`: tokens per second per megawatt of all-in utility power · `tokens_per_s_per_chip` · `usd_per_m_tokens_owner` and `usd_per_m_tokens_rental`: cost per million total tokens at SemiAnalysis's owner (TCO) and rental price per chip-hour · `date`: when the point was measured · `source_url`: the API query · `notes`: InferenceX point id, precision, concurrency, the public GitHub run (or that none is listed), and the per-chip-hour prices used.

Rows come only from `python3 scripts/fetch_inferencex.py`, which copies SemiAnalysis's numbers as published and computes nothing. Each run replaces a model's rows with the current best curve per chip; old values stay in git history. Costs are SemiAnalysis's estimates, not quotes: say so wherever they are shown.

## Before you open a pull request

Run `python3 scripts/check_data.py`. It checks headers, required fields, number and date formats, source links, and that every model in `model_releases.csv` is in `benchmarks.csv`. It also runs on every pull request.
