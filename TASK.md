# TASK.md — backlog

## Done (this iteration)
- [x] ADK 2.11.0 multi-agent pipeline with deterministic intake/verifier/finalizer
- [x] Synthetic datasets, 14 labelled cases, deterministic tools, evaluation harness
- [x] Durable SQLite sessions with safe resume; budgets and failure handling
- [x] Security controls and tests; demo CLI; `adk web` app; Docker; CI

## High priority
- [x] Run live Gemini evaluation (several repetitions), record results, compare with mock (`docs/eval_results_live.md`, 3 repetitions on `google/gemini-2.5-flash` via OpenRouter)
- [x] Validate Gemini `set_model_response` compliance for every output schema — measured per agent by the same run (`docs/eval_results_live.md` identifies `knowledge_researcher` 15/39 and `review_verifier` 24/39 as the main compliance bottlenecks)
- [x] Live-eval tooling: `--repeat N` with spread and per-case stability, per-agent output compliance (schema retries, text answers, fallbacks), mock baseline on the same cases; an answer that breaks its schema now fails only its stage (it used to abort the run)
- [x] Citation relevance check (entity alignment)
- [x] Evidence-sufficiency checks: hypotheses need an anomalous reading that fits their category and must not cite readings the rules count against it; key facts must cite a reading of the metric they name, and a claimed anomaly must not rest on normal readings (verifier matrix: 6/49 -> 49/49 on the new planted defects, 0 new codes on clean runs)
- [x] Held-out split with recorded pre-fix baseline (now a regression set)
- [ ] Independently authored evaluation set (different author)
- [x] Verifier detection matrix: planted defects x all cases vs a clean baseline (`opspilot eval --verifier-matrix`, docs/eval_results_verifier.md)
- [x] Close the matrix's deterministic blind spots: summary/findings agreement, confidence vs rule confidence, ranking vs rule ranking, category/component-type mismatch (semantic errors caught 37/93 -> 69/93)
- [x] Deterministic backstop for overstated certainty: `overstated_certainty` lexicon with negation handling (error unless the leading hypothesis is `strong`, warning otherwise); matrix 69/93 -> 93/93, still 0/45 false positives; plain assertions remain a known miss
- [x] Replay the matrix's `paraphrased_certainty` (and other blind spots) against the live LLM reviewer (`review_verifier` on live `google/gemini-2.5-flash` caught both plain-assertion overconfidence and read-only policy violation with `severity="warning"`)

## Medium priority
- [x] Optional bounded re-investigation loop (`LoopAgent`, max 2) — retries failed stages; off by default (`OPSPILOT_MAX_INVESTIGATION_ROUNDS=2`)
- [x] Semantic embedder option (Gemini embeddings) with an offline cache (`OPSPILOT_EMBEDDER=gemini`, ADR-0011); live validation and cutoff tuning still open
- [x] Read-only `GET /runs/{run_id}` served next to ADK's API (`opspilot serve`, ADR-0010)
- [x] Cost estimation from recorded tokens with configurable price table (`OPSPILOT_PRICE_TABLE`), per run and per agent

## Low priority
- [x] OpenTelemetry exporter configuration example (`docs/observability.md`; export via `uv run --with`, not yet in the lockfile)
- [x] Decide whether to ship the OTLP exporter as an `otel` extra: not until `google-adk` allows `opentelemetry-sdk>=1.43` (ADR-0012)
- [x] Authentication for shared use: `opspilot serve` bearer tokens (`OPSPILOT_API_TOKEN` and/or digests in `OPSPILOT_API_TOKEN_SHA256`, ADR-0013), refuses non-loopback without one; plain `adk api_server` stays loopback-only
- [ ] Per-user identity (OIDC/JWT), roles, rate limiting and TLS options for the shared API; `adk web`/`adk api_server` and the Docker `CMD` remain unauthenticated

## PlateWatch backlog
- [x] Detect/read/tag/store pipeline, vector search, PydanticAI agent, offline demo + tests (#15)
- [x] Live Hugging Face test for user-supplied labelled photos (#16) — **never run against real models**
- [x] Per-image timeout and per-detection exception isolation; sightings count in search results
- [ ] Run the live test; tune model ids and the 80%/50% floors from real output
- [x] Region-specific plate format rules: 9 source-cited patterns in `platewatch/core/formats.py`, `region:<code>` tags, optional strict mode via `PLATEWATCH_REGIONS`; Germany excluded (normalisation destroys its format)
- [ ] Learned embeddings and an ANN index (Qdrant/pgvector) beyond ~10^5 plates
- [x] Read-only `GET /plates/search` API (`platewatch serve`): bounded query/limit, probes, digest-only bearer tokens, refuses a non-loopback bind without one; no rate limiting, identity or TLS
- [x] Detection/OCR evaluation harness on a labelled set: `platewatch eval` with a YAML manifest or filename-labelled folder; separate detection (IoU precision/recall/F1 with greedy box matching), reading (exact rate, mean CER), `needs-review` precision/recall and end-to-end `search_recall@k`; rates with no denominator report `None`, not 0.0; synthetic set with planted miss/FP/OCR-slip/bad-box exercises every branch

## Maintenance
- [ ] Refresh `graphify-out/` locally when convenient (`graphify` runs on a workstation, not in
      cloud sessions — see [PLANNING.md](PLANNING.md)). The committed graph is from 2026-11-28
      (`GRAPH_REPORT.md`, 325 files) and is only three modules behind:
      `traffic-flow-analyzer/trafficflow/core/cache.py`, `platewatch/src/platewatch/api.py`
      and `platewatch/src/platewatch/evaluation.py`. Note that `cost.json` still records only
      the 2026-11-16 run, so it understates when the graph was last built — read the date from
      `GRAPH_REPORT.md` instead.
