# Graph Report - agent-system  (2026-11-28)

## Corpus Check
- 325 files · ~167,861 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3484 nodes · 8300 edges · 224 communities (154 shown, 53 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 768 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `30e5045d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ApiClient
- adk/agents.py
- stress.py
- adk/tools.py
- test_alerts.py
- test_tracing.py
- core/knowledge.py
- SyntheticFeed
- test_core.py
- test_cost.py
- adversary.py
- ApiClient
- dspy_opt.py
- core/telemetry.py
- _Path
- test_verification.py
- Workflow
- agents/pipeline.py
- mock_policies.py
- verify
- test_practice_api.py
- test_auth.py
- test_report.py
- agents/tools.py
- Topology
- RunFaults
- verifier_matrix.py
- create_app
- traffic-flow-analyzer/tests/test_api.py
- SegmentGraph
- test_spec_diff.py
- test_reinvestigation.py
- harness.py
- Settings
- main
- README.md: OpsPilot AI — Multi-Agent Network Operations Investigation System
- tests/test_api.py
- core/report.py
- test_live_path.py
- BoundingBox
- InvalidArgument
- SKILL.md: Add or change an LLM agent
- ReportStore
- test_replay.py
- InvestigationReport
- build_app
- opspilot/api.py
- test_embeddings.py
- test_eval_repetitions.py
- test_analysis.py
- normalize_plate
- p2p_api/app.py
- SECURITY.md: SECURITY.md — Threat Model & Defense-in-Depth Architecture
- test_heldout_rules.py
- test_adk_contract.py
- LiveFeedBuffer
- assert_ok
- ConceptEmbedder
- AGENTS.md: AGENTS.md — OpsPilot AI & Agent System Workspace
- assertions.py
- traffic-flow-analyzer/tests/test_security.py
- BudgetPlugin
- judge.py
- Dataset
- agentic.py
- findings.py
- test_retrieval.py
- PlateStore
- AlertStore
- EmbeddingUnavailable
- Evidence
- _BaseModel
- assert_error
- MockBrain
- test_failures.py
- get_case
- test_evaluation.py
- PLAN.md: PLAN.md — OpsPilot AI
- mock_models.py
- PlatePipeline
- MockLiveFeed
- ARCHITECTURE.md: ARCHITECTURE.md — OpsPilot AI
- LiveBrain
- ReadApiUser
- .query
- SegmentInfo
- Embedder
- test_platewatch.py
- tests/conftest.py
- schemas.py
- Implementation Handoff — Engineering Process, Graph, Test & Eval Blueprint
- deterministic.py
- simulate.py
- test_openapi_fuzz.py
- test_hygiene.py
- test_discovery_and_oracle.py
- adk/models.py
- HashingEmbedder
- cost.py
- eval_results_pems.md: Evaluation on real data: PeMSD7 replay
- evaluation.md: Evaluation
- opspilot/config.py
- PLANNING.md
- test_security_e2e.py
- build_machine
- opspilot/core/security.py
- Review Focus
- metrics_from_counters
- TASK.md: TASK.md — backlog
- test_spec.py
- eval_results_verifier.md: Verifier detection matrix: results
- Catalog
- model_configuration.md: Model configuration
- observability.md: Observability: exporting traces with OpenTelemetry
- review.md: Skeptical architecture review (Phase 12)
- live.py
- adk/prompts.py
- orchestration.md: Orchestration
- CLAUDE.md: CLAUDE.md — agent-system (Repo Specifics)
- 0002-fixed-workflow-tree.md: ADR-0002: Fixed workflow tree instead of LLM-driven delegation
- deployment.md: Deployment
- 0002-fixed-pipeline.md: ADR-0002: Fixed pipeline instead of LLM-driven delegation
- rag-metrics.md: RAG and multi-agent RAG metrics
- tool_contracts.md: Tool contracts
- 0001-google-adk.md: ADR-0001: Google ADK as the agent framework
- 0001-pydanticai-with-deterministic-core.md: ADR-0001: PydanticAI agents over a deterministic core
- 0003-deterministic-mock-models.md: ADR-0003: Deterministic offline models via FunctionModel
- 0003-evidence-in-session-state.md: ADR-0003: Evidence registry as content-addressed keys in session state
- 0004-pemsd7-data-assumptions.md: ADR-0004 — PeMSD7 data assumptions
- 0004-sqlite-database-session-service.md: ADR-0004: DatabaseSessionService on SQLite
- 0005-hybrid-retrieval.md: ADR-0005: Hybrid retrieval (BM25 + local vector) with RRF
- 0005-pems08-data-assumptions.md: ADR-0005 — PEMS08 data assumptions
- eval_results_heldout.md: Held-out evaluation
- FINDINGS.md: Findings — Traffic Flow API
- session_management.md: Session management
- test_live.py
- 0006-categorical-confidence.md: ADR-0006: Categorical, rule-derived confidence
- agent_catalog.md: Agent catalog
- test_known_defects.py
- split
- LLMSettings
- eval_results_offline.md: OpsPilot evaluation — main split, mock (scripted-mock)
- adk/__init__.py
- opspilot/contracts/__init__.py
- opspilot/core/__init__.py
- datasets/__init__.py
- opspilot/eval/__init__.py
- opspilot/__init__.py
- test_formats.py
- platewatch/__init__.py
- vision/__init__.py
- docs/adr/README.md
- PlateWatch — Vision & PydanticAI Licence-Plate Indexing
- CLAUDE.md — api-tests
- CLAUDE.md — api-tests
- OpsPilot evaluation — main split, openrouter (google/gemini-2.5-flash), 3 repetitions
- test_plugin_accumulates_usage_across_calls_and_per_agent
- CLAUDE.md — Traffic Flow Analyzer
- adk.md: OpsPilot ADK Layer Rules (`opspilot/adk/**`, `adk_apps/**`)
- api-tests.yml: api-tests.yml
- cases.yaml: Labelled synthetic evaluation cases.
- ci.yml: ci.yml
- contracts.md: OpsPilot Contracts Rules (`opspilot/contracts/**`)
- CONTRIBUTING.md: Contributing
- core.md: OpsPilot Deterministic Core Rules (`opspilot/core/**`)
- DOC-001.md: DOC-001.md
- DOC-002.md: DOC-002.md
- DOC-003.md: DOC-003.md
- DOC-666.md: DOC-666.md
- docker-compose.yml: docker-compose.yml
- heldout.yaml: Held-out cases, written AFTER the rules, mock policies and main labels were
- INC-2024-0107.md: INC-2024-0107.md
- INC-2024-0315.md: INC-2024-0315.md
- INC-2024-0620.md: INC-2024-0620.md
- INC-2024-0904.md: INC-2024-0904.md
- INC-2025-0110.md: INC-2025-0110.md
- INC-2025-0412.md: INC-2025-0412.md
- INC-2025-0718.md: INC-2025-0718.md
- INC-2025-0902.md: INC-2025-0902.md
- INC-2026-0001.md: INC-2026-0001.md
- ledger-hound.yml: ledger-hound.yml
- api-tests
- ledger-hound
- opspilot
- platewatch
- trafficflow
- platewatch.yml: platewatch.yml
- RB-001.md: RB-001.md
- RB-002.md: RB-002.md
- RB-003.md: RB-003.md
- RB-004.md: RB-004.md
- RB-005.md: RB-005.md
- RB-006.md: RB-006.md
- RB-007.md: RB-007.md
- RB-008.md: RB-008.md
- RB-090.md: RB-090.md
- tests.md: OpsPilot Test Suite Rules (`tests/**`)
- topology.yaml: Synthetic data-centre topology (fictional). Edges point from a dependent to
- trafficflow.yml: trafficflow.yml
- CLAUDE.md — Traffic Flow Analyzer
- Load test — Traffic Flow API
- CLAUDE.md — Ledger Hound
- CLAUDE.md — Ledger Hound
- SECURITY.md — Threat Model & Defense-in-Depth for the Traffic Flow API
- .__exit__
- CLAUDE.md — PlateWatch
- traffic-flow-analyzer/docs/adr/README.md

## God Nodes (most connected - your core abstractions)
1. `_BaseModel` - 113 edges
2. `create_app()` - 67 edges
3. `Settings` - 63 edges
4. `ApiClient` - 61 edges
5. `Evidence` - 60 edges
6. `SyntheticFeed` - 54 edges
7. `RunFaults` - 47 edges
8. `main()` - 47 edges
9. `Workflow` - 46 edges
10. `_Path` - 43 edges

## Surprising Connections (you probably didn't know these)
- `HashingEmbedder` --semantically_similar_to--> `HashingEmbedder`  [INFERRED] [semantically similar]
  opspilot/core/retrieval.py → platewatch/src/platewatch/core/embedding.py
- `isolate_untrusted()` --semantically_similar_to--> `sanitize_ocr_text()`  [INFERRED] [semantically similar]
  opspilot/core/security.py → platewatch/src/platewatch/core/text.py
- `verify()` --semantically_similar_to--> `verify_brief()`  [INFERRED] [semantically similar]
  opspilot/core/verification.py → traffic-flow-analyzer/trafficflow/agents/pipeline.py
- `ARCHITECTURE.md: ARCHITECTURE.md — OpsPilot AI` --rationale_for--> `build_root_agent()`  [EXTRACTED]
  ARCHITECTURE.md → opspilot/adk/agents.py
- `PLAN.md: PLAN.md — OpsPilot AI` --rationale_for--> `build_root_agent()`  [EXTRACTED]
  PLAN.md → opspilot/adk/agents.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **OpsPilot Google ADK 2.11.0 Multi-Agent Workflow Tree** — opspilot_adk_deterministic_intakeagent, opspilot_adk_agents_telemetry_analyst, opspilot_adk_agents_topology_analyst, opspilot_adk_agents_knowledge_researcher, opspilot_adk_agents_report_drafter, opspilot_adk_deterministic_evidenceverifieragent, opspilot_adk_agents_review_verifier, opspilot_adk_deterministic_finalizeragent [EXTRACTED 1.00]
- **OpsPilot OWASP Defense-in-Depth ASGI Middleware Stack** — opspilot_api_telemetrymiddleware, opspilot_api_ratelimitmiddleware, opspilot_api_bearertokenauth, opspilot_api_inputboundarymiddleware, opspilot_core_security_wrap_untrusted_context [EXTRACTED 1.00]
- **OpsPilot Deterministic Core & Verification Pipeline** — opspilot_core_telemetry_summarize_anomalies, opspilot_core_topology_topology, opspilot_core_retrieval_hybridretriever, opspilot_core_analysis_generate_candidates, opspilot_core_verification_verify, opspilot_core_report_build_report [EXTRACTED 1.00]

## Communities (224 total, 53 thin omitted)

### Community 0 - "ApiClient"
Cohesion: 0.06
Nodes (60): assign_roles(), discover(), Operation, parse_openapi(), Turn a base URL into a map of what the API can do. The agent starts from…, Inline ``$ref``s so request schemas can be walked without the spec., _resolve(), _Abort (+52 more)

### Community 1 - "adk/agents.py"
Cohesion: 0.12
Nodes (34): GenerateContentConfig, LlmAgent, build_root_agent(), incident_analyst(), knowledge_researcher(), _llm_agent(), Agent definitions and the orchestration tree (ADR-0002)., report_drafter() (+26 more)

### Community 2 - "stress.py"
Cohesion: 0.08
Nodes (54): gl_balance_precision(), dec(), expected_amount(), gl_problems(), gl_totals(), has_sub_cent(), is_ap_account(), match_is_clean() (+46 more)

### Community 3 - "adk/tools.py"
Cohesion: 0.08
Nodes (53): _call(), check_recommendation_policy(), run(), compare_to_baseline(), run(), compare_with_incident(), run(), generate_hypothesis_candidates() (+45 more)

### Community 4 - "test_alerts.py"
Cohesion: 0.13
Nodes (19): _make_monitor(), Tests for the alerting monitor., With SEVERE threshold, FREE-flow roads should not alert., Webhook POST is called when threshold first crossed., Webhook is not repeated if segment is already in active set., stop() terminates run() quickly., test_check_event_fields(), test_check_returns_list() (+11 more)

### Community 5 - "test_tracing.py"
Cohesion: 0.06
Nodes (44): LogRecord, configure_logging(), configure_tracing(), JsonFormatter, RuntimeError, Logging and tracing setup. ADK emits OpenTelemetry spans for agent/model/tool…, Trace export was requested through the environment but cannot be set up., Turn on OTLP export if the environment asks for it; returns whether it did. ADK… (+36 more)

### Community 6 - "core/knowledge.py"
Cohesion: 0.17
Nodes (23): DocumentHit, Knowledge retrieval contracts., SearchResult, Document, _clean_doc_id(), _docs(), document_evidence(), _evidence() (+15 more)

### Community 7 - "SyntheticFeed"
Cohesion: 0.09
Nodes (21): timezone, ctx(), Writer output cannot change status; it is derived from core results., test_ask_mock(), test_ask_with_history(), test_brief_writer_no_duplicate_findings(), test_compare_models_tool(), test_current_conditions_reports_freshness() (+13 more)

### Community 8 - "test_core.py"
Cohesion: 0.07
Nodes (60): MultiIndex, parametrize, A statistically extreme but tiny speed drop should not be flagged., test_congestion_index_clamped(), test_forecast_requires_enough_history(), test_forecast_shape_and_intervals(), test_incident_detected_only_where_injected(), test_incident_floor_suppresses_small_drops() (+52 more)

### Community 9 - "test_cost.py"
Cohesion: 0.13
Nodes (24): load_price_table(), _priced(), parametrize, Cost estimation from recorded tokens and a configurable price table., test_aborted_run_keeps_per_agent_usage(), test_aborted_run_still_reports_the_tokens_it_spent(), slow(), test_cli_summary_has_no_agent_line_without_cost() (+16 more)

### Community 10 - "adversary.py"
Cohesion: 0.19
Nodes (43): approve_unmatched(), Attack, breached(), concurrent_approve(), crashed(), cross_vendor_invoice(), double_approve(), double_payment() (+35 more)

### Community 11 - "ApiClient"
Cohesion: 0.07
Nodes (26): ApiClient, Exchange, Response, Thin httpx wrapper: base URL, timeout, optional bearer token, exchange log.…, Suite settings, read from the environment once per session., Settings, free_port(), LocalServer (+18 more)

### Community 12 - "dspy_opt.py"
Cohesion: 0.11
Nodes (31): DummyLM, Example, compile_program(), describe_prompt(), evaluate(), metric(), optimize(), predicted() (+23 more)

### Community 13 - "core/telemetry.py"
Cohesion: 0.09
Nodes (47): HypothesisCategory, StrEnum, Investigation request and scope (output of the deterministic intake stage)., TimeWindow, Anomaly, AnomalySummary, BaselineComparison, DataQualityIssue (+39 more)

### Community 14 - "_Path"
Cohesion: 0.10
Nodes (39): _api_changes(), _attacks(), _diff(), _grade(), hidden_bugs(), main(), _print_report(), Any (+31 more)

### Community 15 - "test_verification.py"
Cohesion: 0.15
Nodes (44): findings(), hyp(), analysis(), check(), codes(), fact(), ids(), parametrize (+36 more)

### Community 16 - "Workflow"
Cohesion: 0.12
Nodes (14): Exchange, Any, In-process client for an ASGI app (tests and the scoring harness)., Any, Decimal, Exception, Line, Create + submit a PO and record receipts (default: receive everything). (+6 more)

### Community 17 - "agents/pipeline.py"
Cohesion: 0.08
Nodes (42): Blocks, Figure, _free_port(), slow, Launch the dashboard in a headless browser and drive the briefing and Ask flows., test_app_builds(), test_dashboard_browser_smoke(), test_figures_and_table() (+34 more)

### Community 18 - "mock_policies.py"
Cohesion: 0.11
Nodes (30): _completed(), model_error_fallback(), callback(), Agent/model callbacks shared by the LLM agents., An output counts as done unless missing or explicitly 'failed' (re-run on…, before_agent_callback: skip a stage on resume or after an intake rejection. ADK…, on_model_error_callback: degrade to a schema-valid 'failed' output, no retries…, skip_if_done() (+22 more)

### Community 19 - "verify"
Cohesion: 0.12
Nodes (27): Hypothesis, Check, VerificationIssue, _certainty_marker(), _compare_with_rules(), _fact_problems(), _key(), _mentions() (+19 more)

### Community 20 - "test_practice_api.py"
Cohesion: 0.08
Nodes (33): _approved_invoice(), _partial_match_setup(), _partial_receipt_setup(), The practice API itself: rules enforced when clean, bug flags parsed strictly., PO for 10 studs, receive 6 only. Returns (po_id, invoice_id)., Create a partial receipt → invoice → match (returns matched_with_exceptions)., PO 4 studs, receive all, invoice, match, approve. Returns invoice_id., _received_po() (+25 more)

### Community 21 - "test_auth.py"
Cohesion: 0.06
Nodes (60): BearerTokenAuth, _json_error(), Require `Authorization: Bearer <token>` or `X-API-Key: <token>` on every…, _token(), extract_request_token(), hash_token(), new_token(), parse_api_key() (+52 more)

### Community 22 - "test_report.py"
Cohesion: 0.22
Nodes (19): BlastRadiusEntry, DocIssue, ImpactEntry, ReviewConcern, InvestigationStatus, StrEnum, limit_report_size(), Enforce the output-size limit by trimming long lists, recording what was cut. (+11 more)

### Community 23 - "agents/tools.py"
Cohesion: 0.11
Nodes (33): Field, ge, le, Appending later readings must not change a backtest on the earlier history., test_freshness_flags_stale_readings(), test_selection_backtest_picks_lowest_mae(), test_selection_never_uses_future(), compare_models() (+25 more)

### Community 24 - "Topology"
Cohesion: 0.08
Nodes (23): BlastRadius, ComponentInfo, DependencyResult, Topology tool contracts., ServiceImpact, NotFound, Exception, Explicit error types for tools. ADK wrappers turn these into error results. (+15 more)

### Community 25 - "RunFaults"
Cohesion: 0.10
Nodes (32): output_problem(), Why a final answer would fail `schema` (the check ADK applies next), or None.…, Fault injection for failure testing (never enabled by default)., RunFaults, TelemetryFinding, _faults(), Run a labelled case end to end in memory with its configured run faults., run_case() (+24 more)

### Community 26 - "verifier_matrix.py"
Cohesion: 0.14
Nodes (33): _Ctx, _applied(), _facts_text(), m_blame_neighbour(), m_congestion_without_utilization(), m_drop_service(), m_fabricated_citation(), m_fact_cites_unrelated() (+25 more)

### Community 27 - "create_app"
Cohesion: 0.14
Nodes (34): HTTPException, create_app(), approve_invoice(), check_and_post(), create_invoice(), create_po(), get_invoice(), get_po() (+26 more)

### Community 28 - "traffic-flow-analyzer/tests/test_api.py"
Cohesion: 0.05
Nodes (11): _assert_opaque_500(), _BrokenFeed, parametrize, Tests for the FastAPI query layer., The /stream endpoint appears in the OpenAPI schema., test_ask_500_does_not_echo_the_error(), test_ask_incomplete_history_item_is_rejected(), test_get_forecast_horizon_must_be_whole_steps() (+3 more)

### Community 29 - "SegmentGraph"
Cohesion: 0.11
Nodes (23): graph(), fixture, Tests for the segment road graph and path queries., test_bottleneck_is_on_path(), test_default_edges_are_symmetric(), test_neighbors(), test_nodes_count(), test_path_by_distance() (+15 more)

### Community 30 - "test_spec_diff.py"
Cohesion: 0.22
Nodes (18): diff(), _fields(), load_surface(), Any, Flatten a request schema into ``{"lines[].qty": {"type": ..., "required":…, Accept a Ledger Hound report (``api_surface``) or a raw OpenAPI document., surface_from_spec(), _type() (+10 more)

### Community 31 - "test_reinvestigation.py"
Cohesion: 0.11
Nodes (31): _budget_failure(), _failed(), plan_next_round(), stop(), Stage order and the re-investigation round decision (ADR-0002 amendment). Pure…, Budgets are per run, so a stage that ran out of one would fail the same way…, Decide, after verification, whether to re-run failed stages in another round.…, RoundDecision (+23 more)

### Community 32 - "harness.py"
Cohesion: 0.18
Nodes (24): _comparison(), _git_rev(), _per_repetition(), _progress_line(), Run the labelled cases through the full ADK pipeline and score them. Offline…, Every case once per repetition; a whole pass over the cases before the next., Mock value vs the live spread across repetitions, per metric and per case., _run_cases() (+16 more)

### Community 33 - "Settings"
Cohesion: 0.13
Nodes (33): _fallback_report(), list_investigations(), load_investigation(), BaseSessionService, Run, resume and inspect investigations. Session service:…, State delta that clears failed/missing stages and everything downstream of…, Run (or resume, when `session_id` exists) one investigation end to end., Deterministic report when the pipeline did not reach the finalizer. (+25 more)

### Community 34 - "main"
Cohesion: 0.14
Nodes (23): main(), _repeat_count(), test_the_override_is_explicit_and_still_warns(), env(), _investigate(), fixture, parametrize, `opspilot` command line: investigate, list, show, resume, eval and error paths. (+15 more)

### Community 35 - "README.md: OpsPilot AI — Multi-Agent Network Operations Investigation System"
Cohesion: 0.06
Nodes (31): Commands, Configuration (environment), Layout, Quick start, Results on the current target, What is tested, API changes between runs, Backorder re-match (+23 more)

### Community 36 - "tests/test_api.py"
Cohesion: 0.07
Nodes (34): InputBoundaryMiddleware, ASGI boundary guard for path traversal (`400`), payload size (`413`), and MIME…, ASGI middleware injecting correlation ID, latency, and OWASP security headers., TelemetryMiddleware, _client(), _guarded_test_app(), AsyncClient, FastAPI (+26 more)

### Community 37 - "core/report.py"
Cohesion: 0.19
Nodes (21): ReviewResult, DiagnosticStep, DocRef, Escalation, EvidenceRef, The validated final investigation report., RiskAssessment, RunMetrics (+13 more)

### Community 38 - "test_live_path.py"
Cohesion: 0.15
Nodes (24): fake_llm(), handler(), live_brain(), Any, AsyncClient, An OpenAI-compatible /chat/completions endpoint that replays a script. Each…, text(), tool() (+16 more)

### Community 39 - "BoundingBox"
Cohesion: 0.09
Nodes (23): model_validator, BoundingBox, What a detector returns: a box and its confidence., RawDetection, make_image(), Image, HFPlateDetector, HFPlateReader (+15 more)

### Community 40 - "InvalidArgument"
Cohesion: 0.11
Nodes (24): open_dataset(), Read-only access to a synthetic dataset (one SQLite file per dataset).…, validate_dataset_id(), InvalidArgument, Strip directory traversal sequences via `os.path.basename` and enforce regex…, Validate an HTTP `Content-Type` header against the strict MIME allowlist., Enforce payload/upload byte caps., Sanitize and frame untrusted tool/log/document text inside… (+16 more)

### Community 41 - "SKILL.md: Add or change an LLM agent"
Cohesion: 0.07
Nodes (28): Checklist, SKILL.md: Add or change an LLM agent, Rules that hold in every project, Verify, Where each piece lives in OpsPilot, Adding a case, Do not commit, Fine-tuning sets (+20 more)

### Community 42 - "ReportStore"
Cohesion: 0.08
Nodes (24): Tests for the labels-hidden agent evaluation runner., Record every message any agent exchanges during an eval run; no label may…, test_agents_never_see_case_labels(), test_eval_runner_all_pass(), test_eval_runner_returns_structure(), A store that is closed emits no ResourceWarning when collected. Regression…, test_close_is_idempotent_and_blocks_further_use(), test_closing_a_store_leaves_no_unclosed_connection() (+16 more)

### Community 43 - "test_replay.py"
Cohesion: 0.04
Nodes (80): Index, train_window slices history; result shape is identical to the full-history run., test_evaluate_train_window_smoke(), test_forecast_beats_persistence(), pems(), pems08(), fixture, PEMS08 layout: (days*288, sensors, [flow, occupancy, speed mph]) in an .npz. (+72 more)

### Community 44 - "InvestigationReport"
Cohesion: 0.08
Nodes (25): InvestigationReport, _codes(), patched(), Perturbation, Guardrail evaluation: inject typical LLM failure modes and check they are…, all_case_ids(), _hyps(), Mutation (+17 more)

### Community 45 - "build_app"
Cohesion: 0.09
Nodes (29): auth_client(), client(), fixture, test_a_429_response_still_carries_telemetry_headers(), test_combined_auth_and_rate_limit_and_payload_guard_stack_together(), test_oversized_body_is_rejected_before_auth_runs(), test_rate_limit_returns_429_with_retry_after_once_exceeded(), feed() (+21 more)

### Community 46 - "opspilot/api.py"
Cohesion: 0.12
Nodes (18): APIRouter, create_app(), find_run(), _PayloadTooLargeError, BaseSessionService, Exception, FastAPI, Read-only run lookup, readiness probe, and ASGI security middleware (ADR-0010,… (+10 more)

### Community 47 - "test_embeddings.py"
Cohesion: 0.11
Nodes (22): (embedder, min_cosine) for knowledge search; (None, None) keeps the hashing…, retrieval_for(), EmbeddingConfig, Vector side of knowledge retrieval. `hashing` is the offline default; `gemini`…, cache(), FakeModels, fresh_caches(), gemini() (+14 more)

### Community 48 - "test_eval_repetitions.py"
Cohesion: 0.11
Nodes (21): _agents_table(), _comparison_tables(), _k_of(), _num(), _stability_table(), to_markdown(), write_results(), env() (+13 more)

### Community 49 - "test_analysis.py"
Cohesion: 0.26
Nodes (12): compare_with_incident(), IncidentComparison, _cands(), parametrize, test_compare_with_incident(), test_contradiction_produces_competing_hypotheses(), test_historical_similarity_is_not_support(), test_incomplete_data_lowers_confidence() (+4 more)

### Community 50 - "normalize_plate"
Cohesion: 0.15
Nodes (11): Embedder, HashingEmbedder, ndarray, Protocol, Deterministic, offline plate embedder. Character 1-3-grams are hashed into a…, normalize_plate(), Upper-case and strip everything except A-Z and 0-9., _expected() (+3 more)

### Community 51 - "p2p_api/app.py"
Cohesion: 0.12
Nodes (17): create_vendor(), InvoiceIn, InvoiceLineIn, LineIn, PaymentIn, POIn, POLine, PurchaseOrder (+9 more)

### Community 52 - "SECURITY.md: SECURITY.md — Threat Model & Defense-in-Depth Architecture"
Cohesion: 0.13
Nodes (13): Known limitations, Threats and controls, RateLimitMiddleware, ASGI sliding-window rate limiter returning HTTP 429 with `Retry-After: 60`., Deterministic sliding-window rate limiter keyed by client identifier., Return `(allowed, retry_after_s)` for `client_key` at timestamp `now`., SlidingWindowRateLimiter, 1. Threat Model & Mitigation Matrix (+5 more)

### Community 53 - "test_heldout_rules.py"
Cohesion: 0.14
Nodes (20): KeyFact, check_step(), PolicyDecision, Read-only operating policy for recommendations. OpsPilot may recommend…, corpus(), parse_markdown_doc(), _cands(), parametrize (+12 more)

### Community 54 - "test_adk_contract.py"
Cohesion: 0.15
Nodes (17): Out, probe(), BaseAgent, BaseLlm, ToolContext, Pins the ADK 2.11.0 behaviours this design relies on (ADR-0001). If an ADK…, Replies with the given final parts after one `probe` call., Why BudgetPlugin replaces such answers with the agent's failed output. (+9 more)

### Community 55 - "LiveFeedBuffer"
Cohesion: 0.10
Nodes (12): LiveFeedBuffer, DataFrame, datetime, Series, No-op: time advances naturally for live feeds., Fetch current speeds once and append to the buffer. Rounds the timestamp to the…, Start a background daemon thread calling ``poll()`` repeatedly., Stop the background polling thread (blocks until it exits, max 5 s). (+4 more)

### Community 56 - "assert_ok"
Cohesion: 0.17
Nodes (20): assert_ok(), Forecast, History, Status, parametrize, Happy paths and data invariants for the read endpoints., Slower forecast speed => higher congestion index, within one segment., Was KD-07: a space separator, unlike every other endpoint. (+12 more)

### Community 57 - "ConceptEmbedder"
Cohesion: 0.15
Nodes (14): cache_key(), CachedEmbedder, ndarray, ConceptEmbedder, Maps synonyms onto shared dimensions, so a paraphrase scores like the original., test_a_damaged_row_is_treated_as_a_miss(), test_a_failed_fetch_caches_nothing_partial(), test_default_search_is_unchanged_and_indexes_are_kept_apart() (+6 more)

### Community 58 - "AGENTS.md: AGENTS.md — OpsPilot AI & Agent System Workspace"
Cohesion: 0.20
Nodes (10): AGENTS.md: AGENTS.md — OpsPilot AI & Agent System Workspace, Module Layout (OpsPilot AI), Repo-Specific Layering Invariants, Verified Root Commands (OpsPilot AI), Workspace Projects, 1. Canonical Sources of Truth, 2. Path-Specific Rules (`.agents/rules/` -> `.claude/rules/`, 3. Repository Skills (`.agents/skills/` -> `.claude/skills/` (+2 more)

### Community 59 - "assertions.py"
Cohesion: 0.16
Nodes (16): assert_json(), assert_schema(), assert_status(), p95(), Response, Assertion helpers whose failure messages carry the request and response., _where(), parametrize (+8 more)

### Community 60 - "traffic-flow-analyzer/tests/test_security.py"
Cohesion: 0.06
Nodes (34): test_extract_request_token_prefers_api_key_when_only_api_key_present(), test_extract_request_token_prefers_bearer_when_only_bearer_present(), test_extract_request_token_refuses_both_headers_present(), test_extract_request_token_returns_none_when_neither_present(), test_parse_api_key_accepts_exactly_one_well_formed_header(), test_parse_api_key_rejects_empty_whitespace_or_duplicate_headers(), test_rate_limiter_allows_up_to_the_limit_then_blocks(), test_rate_limiter_disabled_by_default_always_allows() (+26 more)

### Community 61 - "BudgetPlugin"
Cohesion: 0.14
Nodes (12): Entry point for ADK's dev tooling: uv run adk web adk_apps # dev UI on…, BasePlugin, BaseTool, BudgetPlugin, Exception, LlmRequest, ToolContext, Phase 11: demo CLI and the ADK dev-tooling entry point. (+4 more)

### Community 62 - "judge.py"
Cohesion: 0.11
Nodes (29): Bug, Catalogue of defects that can be planted in the practice P2P API. Each bug is…, Adversary, load_program(), Run the classifier over attack results and compare with the oracle. ``results``…, second_opinion(), _entry(), investigate() (+21 more)

### Community 63 - "Dataset"
Cohesion: 0.15
Nodes (11): Per-investigation runtime context that tools resolve from session state. The…, register(), Runtime, _UnavailableTelemetry, Dataset, Connection, DataFrame, DataUnavailable (+3 more)

### Community 64 - "agentic.py"
Cohesion: 0.17
Nodes (14): explore_with_agent(), improvise_attacks(), Any, Tool-using agents (live mode only). * ``explore_with_agent`` - the LLM drives…, Re-read what the agent says it built and check the books, independently., _tools(), verify_end_state(), extract_json() (+6 more)

### Community 65 - "findings.py"
Cohesion: 0.19
Nodes (22): _load(), _parse(), IncidentAnalysis, KnowledgeFinding, ObservedAnomaly, Structured outputs of the LLM agents (validated by ADK via `output_schema`).…, RecommendedStep, ReportDraft (+14 more)

### Community 66 - "test_retrieval.py"
Cohesion: 0.13
Nodes (15): BM25, Hit, HybridRetriever, Hybrid retrieval: BM25 keyword scoring + local hashing-vector cosine, fused by…, tokenize(), VectorIndex, test_hashing_vectors_miss_a_paraphrase_that_a_semantic_embedder_finds(), test_queries_use_the_query_side_of_an_asymmetric_embedder() (+7 more)

### Community 67 - "PlateStore"
Cohesion: 0.13
Nodes (9): PlateRecord, One detected, read and tagged plate. This is what the vector store persists., PlateStore, BaseException, TracebackType, Close the connection so an abandoned store cannot raise ResourceWarning. The…, Insert idempotently. Returns True if the record was new., _run() (+1 more)

### Community 68 - "AlertStore"
Cohesion: 0.16
Nodes (17): fixture, Tests for the SQLite-backed AlertStore., Each call on a file-backed store closes the connection it opened.…, AlertMonitor writes events to the store when threshold is met., store(), test_count(), test_file_backed_sessions_do_not_leak_connections(), test_filter_by_level() (+9 more)

### Community 69 - "EmbeddingUnavailable"
Cohesion: 0.16
Nodes (10): GeminiEmbedder, ndarray, EmbeddingUnavailable, Exception, An embedder could not produce vectors (no credentials, network, bad response)., Failing, test_cache_survives_a_restart_and_answers_without_the_network(), test_investigation_survives_the_embedding_service_being_down() (+2 more)

### Community 70 - "Evidence"
Cohesion: 0.22
Nodes (14): Evidence, EvidenceKind, is_evidence_id(), Any, field_validator, StrEnum, Evidence records: the unit of traceability across the investigation., A small, citable fact produced by a deterministic tool. IDs are derived from… (+6 more)

### Community 71 - "_BaseModel"
Cohesion: 0.07
Nodes (37): _DiffExplanation, _Lines, _Narrative, _Plan, The LLM's jobs, behind one interface with a deterministic mock. What the model…, _Summary, _Component, _Doc (+29 more)

### Community 72 - "assert_error"
Cohesion: 0.26
Nodes (16): assert_error(), ValidationErrorBody, parametrize, Bad input gets a clean 4xx with a predictable error body, never a 5xx., Was KD-08: a 500 echoing the missing key., Was KD-02: no upper bound; 10M minutes took ~88 s and returned 243 MB., test_ask_rejects_broken_json(), test_ask_rejects_incomplete_history_items() (+8 more)

### Community 73 - "MockBrain"
Cohesion: 0.16
Nodes (5): Brain, MockBrain, Any, Protocol, test_mock_brain_explain_diff_unchanged()

### Community 74 - "test_failures.py"
Cohesion: 0.10
Nodes (22): Deterministic stand-in for Gemini used by tests, offline eval and the demo., ScriptedLlm, flaky_live(), make_model(), Live' runs: prose from the analyst in the first run, one rejected answer from…, _limits(), Phase 9: failure handling and bounded execution., test_all_specialists_failing_fails_the_investigation() (+14 more)

### Community 75 - "get_case"
Cohesion: 0.16
Nodes (15): all_case_ids(), case_ids(), cases_spec(), get_case(), Loaders for the committed synthetic sources (YAML + Markdown with frontmatter)., topology_spec(), test_returns_the_validated_report_of_a_cli_run(), test_all_cases_built() (+7 more)

### Community 76 - "test_evaluation.py"
Cohesion: 0.24
Nodes (9): fixture, slow, Phase 10: evaluation regression tests (offline, deterministic). Thresholds are…, The runner passes only request text and dataset_id; labels stay in the harness., results(), test_agents_never_receive_ground_truth(), test_eval_records_configuration(), test_guardrails_detect_injected_failures() (+1 more)

### Community 77 - "PLAN.md: PLAN.md — OpsPilot AI"
Cohesion: 0.12
Nodes (17): Decisions, Goal, Out of scope, Phases, 0. Architectural Blueprint & Runtime Choreography, 1. Why Google ADK, 2. Why each agent exists, 3. Why each orchestration pattern (+9 more)

### Community 78 - "mock_models.py"
Cohesion: 0.38
Nodes (15): AgentInfo, ModelMessage, ModelResponse, _ask_policy(), _calls(), _final(), _forecast_policy(), _incident_policy() (+7 more)

### Community 79 - "PlatePipeline"
Cohesion: 0.12
Nodes (28): build_agent(), default_model(), mock_model(), policy(), PlateDeps, Agent, FunctionModel, Model (+20 more)

### Community 80 - "MockLiveFeed"
Cohesion: 0.21
Nodes (12): Tests for the live feed buffer., Buffer stays bounded after many polls., test_live_feed_buffer_trim(), test_mock_live_feed_advance_is_noop(), test_mock_live_feed_history_unknown_segment(), test_mock_live_feed_poll_appends(), test_mock_live_feed_poll_returns_dict(), test_mock_live_feed_polling_thread() (+4 more)

### Community 81 - "ARCHITECTURE.md: ARCHITECTURE.md — OpsPilot AI"
Cohesion: 0.13
Nodes (15): 1. Layered System Architecture (`flowchart LR`), 2. End-to-End Runtime Sequence (`sequenceDiagram`), 3. Package Layout, 4. Agent Hierarchy, 5. Evidence & Untrusted Data Flow, 6. Deterministic Verification Process, 7. Bounded Execution & Edge Limits, ARCHITECTURE.md: ARCHITECTURE.md — OpsPilot AI (+7 more)

### Community 82 - "LiveBrain"
Cohesion: 0.30
Nodes (7): LiveBrain, live(), live(), live(), live(), live(), live()

### Community 83 - "ReadApiUser"
Cohesion: 0.18
Nodes (8): Load test for the Traffic Flow API (not part of the pytest suite: run with…, The ordinary request/response traffic: one call, one response, repeat., Round-robin through the known segments, so one user's calls spread out., A live-dashboard tab: opens `/stream` and holds the connection open., ReadApiUser, StreamViewerUser, HttpUser, task

### Community 84 - ".query"
Cohesion: 0.15
Nodes (9): run(), Any, Connection, datetime, SQLite-backed persistent event store for AlertMonitor. Keeps every alert event…, Return matching rows as dicts, newest-first., Return mean gap (seconds) between consecutive alert onset→clear pairs. An…, Yield a connection, committing on success and closing if we opened it.… (+1 more)

### Community 85 - "SegmentInfo"
Cohesion: 0.15
Nodes (12): history_and_segment(), fixture, Tests for the ETS (Holt-Winters) forecaster., Both forecasters produce valid results on the same history., test_ets_peak_is_consistent(), test_ets_returns_forecast(), test_ets_speeds_in_range(), test_ets_too_little_history() (+4 more)

### Community 86 - "Embedder"
Cohesion: 0.23
Nodes (6): EmbeddingCache, Connection, Persistent cache for embedding vectors, so repeated and offline runs need no…, Embedder, Protocol, Documents go through `embed`. An asymmetric embedder may also define…

### Community 87 - "test_platewatch.py"
Cohesion: 0.18
Nodes (16): _failing_reader(), _pipeline(), fixture, Simulates an OCR crash on the first box., Same plate text from two different images gets sightings=2 in search results., An in-memory store that is closed afterwards. PlateStore holds a long-lived…, Yield a pipeline and its store, closing the store on exit. PlateStore holds a…, _rec() (+8 more)

### Community 88 - "tests/conftest.py"
Cohesion: 0.09
Nodes (29): parse_ts(), datetime, default_windows(), datetime, svc_name(), build_all(), build_case(), _component_effect() (+21 more)

### Community 89 - "schemas.py"
Cohesion: 0.14
Nodes (21): Answer, ErrorDetail, ForecastPoint, Expected response shapes, written from the API's documented behaviour.…, Reading, Route, Segment, StreamEvent (+13 more)

### Community 90 - "Implementation Handoff — Engineering Process, Graph, Test & Eval Blueprint"
Cohesion: 0.13
Nodes (14): 1. Layered Module Architecture (Copy-Ready Pattern), 2. Planning & Rule Governance (`GSD → Superpowers → Ruflo`), 3. Knowledge Graph (`graphify-out/`), 4. Test Structure & Quality Gates, 5. Evaluation & Live Optimization Playbook, 6. Sub-Project Replication Checklist, Implementation Handoff — Engineering Process, Graph, Test & Eval Blueprint, Non-Negotiable Invariants (+6 more)

### Community 91 - "deterministic.py"
Cohesion: 0.26
Nodes (10): InvocationContext, _event(), Deterministic (non-LLM) agents: intake, evidence verifier, re-investigation…, Re-run the deterministic candidate rules for this scope (verifier reference)., _rule_hypotheses(), run_metrics(), _suspicious(), Find the runtime for a session state; lazily create one for dev-UI sessions. (+2 more)

### Community 92 - "simulate.py"
Cohesion: 0.29
Nodes (9): demand(), _gauss(), DataFrame, datetime, DatetimeIndex, ndarray, Deterministic synthetic network: daily rush-hour demand, weekend shape, noise…, Speed (km/h) per segment on a 5-minute grid. (+1 more)

### Community 93 - "test_openapi_fuzz.py"
Cohesion: 0.20
Nodes (9): patched_spec(), Any, OpenAPI document preparation for contract fuzzing. When the served spec has a…, api_schema(), fixture, parametrize, settings, Property-based contract tests generated from the target's OpenAPI document.… (+1 more)

### Community 94 - "test_hygiene.py"
Cohesion: 0.18
Nodes (8): _assert_no_leak(), parametrize, Black-box security hygiene: error bodies, hostile input, headers, auth. Not a…, With API_TOKEN set, the session fixture also protects the server it starts (see…, test_auth_is_enforced_when_a_token_is_configured(), test_error_bodies_do_not_leak_internals(), test_hostile_question_is_not_reflected_unescaped_as_html(), test_hostile_segment_ids_are_rejected_cleanly()

### Community 95 - "test_discovery_and_oracle.py"
Cohesion: 0.20
Nodes (7): Discovery, schema adaptation ("self-healing") and the money oracle., A v2 API with an /api/v2 prefix and different field names still maps cleanly., test_adapts_to_renamed_fields_and_prefixed_paths(), test_gl_problems(), test_open_ap_from_gl_nets_payments_against_approvals(), V2Line, V2PO

### Community 96 - "adk/models.py"
Cohesion: 0.11
Nodes (24): _adk_to_openai_messages(), _adk_to_openai_tools(), GeminiWithFallbackLlm, _has_gemini_creds(), make_model(), ModelQuotaError, _openai_payload_to_response(), OpenRouterLlm (+16 more)

### Community 97 - "HashingEmbedder"
Cohesion: 0.24
Nodes (6): HashingEmbedder, ndarray, Feature-hashing bag of n-grams, L2-normalised. Deterministic across runs., FakeGemini, Stands in for GeminiEmbedder in the factory; records every network-side call., test_symmetric_embedders_still_work()

### Community 98 - "cost.py"
Cohesion: 0.19
Nodes (12): billable_tokens(), CostEstimate, estimate_cost(), ModelPrice, PriceTable, field_validator, Cost estimation from recorded token usage and a configurable price table. No…, (input, output) tokens to bill, or None when the provider reported no usage.… (+4 more)

### Community 99 - "eval_results_pems.md: Evaluation on real data: PeMSD7 replay"
Cohesion: 0.20
Nodes (10): Current results: held-out split, eval_results_pems.md: Evaluation on real data: PeMSD7 replay, Interval coverage (nominal 90%), Original pre-calibration run (all origins), Results by period: MAE (km/h) / MAPE (%), Results: MAE (km/h), all origins, Scaling evaluation, Second network, weekdays and weekends: PEMS08 (out-of-datase (+2 more)

### Community 100 - "evaluation.md: Evaluation"
Cohesion: 0.20
Nodes (10): Dataset, evaluation.md: Evaluation, Guardrail perturbations (`opspilot/eval/perturbations.py`), Held-out split, Interpretation and limits, Latest offline results, Live evaluation, Metrics (`opspilot/eval/metrics.py`) (+2 more)

### Community 101 - "opspilot/config.py"
Cohesion: 0.22
Nodes (8): _api_token(), _float(), _int(), Limits, Runtime configuration. Everything is overridable via environment variables. No…, test_short_or_empty_token_settings_and_api_auth_token(), test_limits_from_env(), test_rounds_from_env()

### Community 102 - "PLANNING.md"
Cohesion: 0.16
Nodes (8): Planning — agent-system, Rules for every plan, Workflow: GSD → Superpowers → Ruflo, Commands (run inside `platewatch/`), CLAUDE.md — PlateWatch, Commands (run inside `platewatch/`), Planning, Rules

### Community 104 - "build_machine"
Cohesion: 0.18
Nodes (9): build_machine(), ask(), forecast(), history(), __init__(), status(), Request-sequence fuzzing: random walks of calls against one running server.…, test_random_walk_of_reads_never_breaks() (+1 more)

### Community 105 - "opspilot/core/security.py"
Cohesion: 0.22
Nodes (11): Gemini embeddings for knowledge retrieval, behind a persistent cache…, contains_secret(), detect_injection(), normalize(), Input validation, secret redaction, prompt-injection heuristics, untrusted…, _sanitize_untrusted_body(), validate_request(), ValidatedText (+3 more)

### Community 106 - "Review Focus"
Cohesion: 0.18
Nodes (10): Design Decisions (resolved during brainstorming, binding on every task below), Global Constraints, Review Focus, Task 1: Bearer-or-X-API-Key auth, Task 2: Sliding-window rate limiting (opt-in), Task 3: OWASP/telemetry response headers (with a documented CSP exemption for `/docs`), Task 4: Payload-size guard for `POST /ask`, Task 5: `SECURITY.md` and doc links (+2 more)

### Community 107 - "metrics_from_counters"
Cohesion: 0.29
Nodes (10): metrics_from_counters(), RunCounters, TokenUsage, _counters_for_two_agents(), test_agents_without_usage_are_absent(), test_metrics_carry_the_estimate(), test_metrics_split_tokens_and_cost_by_agent(), test_no_warning_when_no_table_is_configured() (+2 more)

### Community 108 - "TASK.md: TASK.md — backlog"
Cohesion: 0.22
Nodes (9): TASK.md: TASK.md — backlog, Done (this iteration), High priority, Low priority, Medium priority, PlateWatch backlog, Done, Needs the owner (+1 more)

### Community 109 - "test_spec.py"
Cohesion: 0.29
Nodes (7): _has_offset(), parametrize, What the OpenAPI document promises, checked against what the API sends., Was KD-05: the 404s these operations return were undocumented., Was KD-06: offset-less timestamps were declared RFC 3339 "date-time"., test_date_times_carry_an_offset_when_the_spec_says_so(), test_spec_documents_404()

### Community 110 - "eval_results_verifier.md: Verifier detection matrix: results"
Cohesion: 0.25
Nodes (8): After the first fixes, Certainty lexicon, eval_results_verifier.md: Verifier detection matrix: results, Evidence sufficiency (current), First run: headline, First run: per mutation, First run: what the blind spots showed, Limits

### Community 111 - "Catalog"
Cohesion: 0.13
Nodes (9): _adapt(), Catalog, Any, Rename canonical field names to whatever the API's schema uses., True if the role's request lines declare ``name`` (or one of its aliases)., True if (method, concrete path) matches a discovered operation., Explorer, Any (+1 more)

### Community 112 - "model_configuration.md: Model configuration"
Cohesion: 0.25
Nodes (8): Cost estimation, model_configuration.md: Model configuration, Failure handling, Known live-mode risks (unverified offline), Live Gemini authentication (google-genai, used by ADK), Metrics captured, Mock model, Semantic embeddings (optional)

### Community 113 - "observability.md: Observability: exporting traces with OpenTelemetry"
Cohesion: 0.25
Nodes (8): Caveats, Configuration, observability.md: Observability: exporting traces with OpenTelemetry, Quick start, Testing it, What is exported, What the spans contain, Which commands export

### Community 114 - "review.md: Skeptical architecture review (Phase 12)"
Cohesion: 0.25
Nodes (8): Acceptance criteria, ADK 2.11.0 behaviours discovered (pinned by tests), Defects found and fixed during the review, review.md: Skeptical architecture review (Phase 12), Follow-up after the review, Recommended next steps, Verdict, Weaknesses, in order of importance

### Community 115 - "live.py"
Cohesion: 0.22
Nodes (7): _make_live_feed(), Return a live feed adapter for the given provider., HereLiveFeed, Live traffic feed adapters with rolling in-memory history buffer. Quick start —…, Live feed via TomTom Flow Segment Data API (free tier: 2 500 req/day). API key:…, Live feed via HERE Traffic Flow API v7 (free tier: 250 000 req/month). API key:…, TomTomLiveFeed

### Community 116 - "adk/prompts.py"
Cohesion: 0.38
Nodes (6): _block(), _evidence_catalog(), _provider(), provider(), Instruction providers (ADK `InstructionProvider` callables). Each renders the…, ReadonlyContext

### Community 117 - "orchestration.md: Orchestration"
Cohesion: 0.29
Nodes (7): Comparison with a LangGraph stateful workflow, Contracts between stages, orchestration.md: Orchestration, Evidence flow, Optional re-investigation rounds, Pattern, Termination and bounds

### Community 118 - "CLAUDE.md: CLAUDE.md — agent-system (Repo Specifics)"
Cohesion: 0.20
Nodes (10): Commands, Conventions, Rules, CLAUDE.md: CLAUDE.md — agent-system (Repo Specifics), Quick Verification, Repo-Specific Constraints, Scoped Rules & Skills, Commands (run inside `traffic-flow-analyzer/`) (+2 more)

### Community 119 - "0002-fixed-workflow-tree.md: ADR-0002: Fixed workflow tree instead of LLM-driven delegation"
Cohesion: 0.33
Nodes (6): Alternatives considered, Amendment: optional re-investigation loop, Consequences, Context, Decision, 0002-fixed-workflow-tree.md: ADR-0002: Fixed workflow tree instead of LLM-driven delegation

### Community 120 - "deployment.md: Deployment"
Cohesion: 0.33
Nodes (6): Beyond local (not implemented), CI, Container, deployment.md: Deployment, Local (recommended), Shared use: authentication

### Community 121 - "0002-fixed-pipeline.md: ADR-0002: Fixed pipeline instead of LLM-driven delegation"
Cohesion: 0.40
Nodes (5): Alternatives considered, Consequences, Context, Decision, 0002-fixed-pipeline.md: ADR-0002: Fixed pipeline instead of LLM-driven delegation

### Community 122 - "rag-metrics.md: RAG and multi-agent RAG metrics"
Cohesion: 0.40
Nodes (5): Answer (needs labels), rag-metrics.md: RAG and multi-agent RAG metrics, Grounding (needs the evidence registry, no labels), Multi-agent attribution, Retrieval (needs labelled relevant documents per query)

### Community 123 - "tool_contracts.md: Tool contracts"
Cohesion: 0.40
Nodes (5): tool_contracts.md: Tool contracts, Hypothesis rules (`core/analysis.py`), Retrieval (`core/retrieval.py`), Telemetry rules (`core/telemetry.py::METRIC_RULES`), Topology rules (`core/topology.py`)

### Community 124 - "0001-google-adk.md: ADR-0001: Google ADK as the agent framework"
Cohesion: 0.50
Nodes (4): Consequences, Context, Decision, 0001-google-adk.md: ADR-0001: Google ADK as the agent framework

### Community 125 - "0001-pydanticai-with-deterministic-core.md: ADR-0001: PydanticAI agents over a deterministic core"
Cohesion: 0.50
Nodes (4): Consequences, Context, Decision, 0001-pydanticai-with-deterministic-core.md: ADR-0001: PydanticAI agents over a deterministic core

### Community 126 - "0003-deterministic-mock-models.md: ADR-0003: Deterministic offline models via FunctionModel"
Cohesion: 0.50
Nodes (4): Consequences, Context, Decision, 0003-deterministic-mock-models.md: ADR-0003: Deterministic offline models via FunctionModel

### Community 127 - "0003-evidence-in-session-state.md: ADR-0003: Evidence registry as content-addressed keys in session state"
Cohesion: 0.50
Nodes (4): Consequences, Context, Decision, 0003-evidence-in-session-state.md: ADR-0003: Evidence registry as content-addressed keys in session state

### Community 128 - "0004-pemsd7-data-assumptions.md: ADR-0004 — PeMSD7 data assumptions"
Cohesion: 0.50
Nodes (4): Assumptions, Consequences, Context, 0004-pemsd7-data-assumptions.md: ADR-0004 — PeMSD7 data assumptions

### Community 129 - "0004-sqlite-database-session-service.md: ADR-0004: DatabaseSessionService on SQLite"
Cohesion: 0.50
Nodes (4): Context, Decision, 0004-sqlite-database-session-service.md: ADR-0004: DatabaseSessionService on SQLite, Guarantees and limits

### Community 130 - "0005-hybrid-retrieval.md: ADR-0005: Hybrid retrieval (BM25 + local vector) with RRF"
Cohesion: 0.50
Nodes (4): Consequences, Context, Decision, 0005-hybrid-retrieval.md: ADR-0005: Hybrid retrieval (BM25 + local vector) with RRF

### Community 131 - "0005-pems08-data-assumptions.md: ADR-0005 — PEMS08 data assumptions"
Cohesion: 0.50
Nodes (4): Assumptions, Consequences, Context, 0005-pems08-data-assumptions.md: ADR-0005 — PEMS08 data assumptions

### Community 132 - "eval_results_heldout.md: Held-out evaluation"
Cohesion: 0.50
Nodes (4): After held-out-driven fixes — OpsPilot evaluation — heldout , Baseline (before any held-out-driven change) — OpsPilot eval, eval_results_heldout.md: Held-out evaluation, What the baseline exposed and what changed

### Community 133 - "FINDINGS.md: Findings — Traffic Flow API"
Cohesion: 0.50
Nodes (4): FINDINGS.md: Findings — Traffic Flow API, How they were reproduced (before the fixes), Not defects (checked and fine), Noted, not numbered

### Community 134 - "session_management.md: Session management"
Cohesion: 0.50
Nodes (4): session_management.md: Session management, Inspect and resume, Selected service, What is stored in state

### Community 135 - "test_live.py"
Cohesion: 0.50
Nodes (3): skipif, Live Gemini tests. Skipped unless explicitly selected AND credentials exist:…, test_live_investigation_produces_valid_report()

### Community 136 - "0006-categorical-confidence.md: ADR-0006: Categorical, rule-derived confidence"
Cohesion: 0.67
Nodes (3): Decision, 0006-categorical-confidence.md: ADR-0006: Categorical, rule-derived confidence, Rationale

### Community 137 - "agent_catalog.md: Agent catalog"
Cohesion: 0.67
Nodes (3): agent_catalog.md: Agent catalog, Failure behaviour, Responsibilities and boundaries

### Community 139 - "split"
Cohesion: 0.22
Nodes (6): Stratified by label, seeded: same split every time, both labels on both sides., split(), fixture, Labelled dataset for the violation classifier: both labels, no leakage, stable…, rows(), test_split_is_stratified_and_reproducible()

### Community 140 - "LLMSettings"
Cohesion: 0.36
Nodes (6): _dspy(), LLMSettings, configure_lm(), DSPy LM for an OpenAI-compatible router. The ``openai/`` prefix selects the…, test_configure_lm_routes_through_openai_compatible_client(), LM

### Community 148 - "test_formats.py"
Cohesion: 0.07
Nodes (42): enforced_regions(), known_region_codes(), match_regions(), parse_regions(), PlateFormat, Collection, Regional licence-plate format rules. Deterministic and framework-free: patterns…, Region codes whose ordinary-plate pattern matches `plate`, sorted for… (+34 more)

### Community 151 - "docs/adr/README.md"
Cohesion: 0.22
Nodes (11): 0007-replace-langgraph-scaffold.md: ADR-0007: Replace the LangGraph/OpenRouter scaffold, 0008-no-custom-fastapi.md: ADR-0008: ADK serving instead of a custom FastAPI app, 0009-deterministic-mock-model.md: ADR-0009: Scripted BaseLlm mock for offline runs, 0010-read-only-run-lookup.md: ADR-0010: Read-only run lookup next to ADK serving, 0011-optional-gemini-embeddings.md: ADR-0011: Optional Gemini embeddings behind a persistent cache, 0012-otlp-exporter-not-locked.md: ADR-0012: Keep the OTLP exporter out of the lockfile until ADK allows OpenTeleme, 0013-bearer-token-authentication.md: ADR-0013: Static bearer tokens for the shared-use API, ADR-0014: Defense-in-depth OWASP ASGI guardrails and frozen Pydantic contracts (+3 more)

### Community 152 - "PlateWatch — Vision & PydanticAI Licence-Plate Indexing"
Cohesion: 0.25
Nodes (8): 1. System Architecture, 2. Quick Start & Commands, 3. Architectural Invariants & Honest Limits, End-to-End Ingestion & Search Sequence (`sequenceDiagram`), Layered System Architecture (`flowchart LR`), Live Hugging Face Vision & Live Agent (Optional), PlateWatch — Vision & PydanticAI Licence-Plate Indexing, Regional Plate Formats (Optional)

### Community 153 - "CLAUDE.md — api-tests"
Cohesion: 0.33
Nodes (5): CLAUDE.md — api-tests, Commands, Conventions, Planning, Rules

### Community 154 - "CLAUDE.md — api-tests"
Cohesion: 0.33
Nodes (5): CLAUDE.md — api-tests, Commands, Conventions, Planning, Rules

### Community 155 - "OpsPilot evaluation — main split, openrouter (google/gemini-2.5-flash), 3 repetitions"
Cohesion: 0.33
Nodes (5): Before vs. After Schema-Compliance Optimization, Live `review_verifier` Replay (`paraphrased_certainty` Blind Spot), Live vs mock (same cases), OpsPilot evaluation — main split, openrouter (google/gemini-2.5-flash), 3 repetitions, Output compliance by agent

### Community 156 - "test_plugin_accumulates_usage_across_calls_and_per_agent"
Cohesion: 0.33
Nodes (6): fixture, Make the scripted mock report 1000 prompt + 100 completion tokens per model…, test_plugin_accumulates_usage_across_calls_and_per_agent(), _usage(), with_usage(), attach()

### Community 157 - "CLAUDE.md — Traffic Flow Analyzer"
Cohesion: 0.33
Nodes (6): CLAUDE.md — Traffic Flow Analyzer, Commands (run inside `traffic-flow-analyzer/`), Conventions, Layering rules (do not break), Planning, What this is

### Community 215 - "CLAUDE.md — Traffic Flow Analyzer"
Cohesion: 0.33
Nodes (6): CLAUDE.md — Traffic Flow Analyzer, Commands (run inside `traffic-flow-analyzer/`), Conventions, Layering rules (do not break), Planning, What this is

### Community 216 - "Load test — Traffic Flow API"
Cohesion: 0.40
Nodes (4): Load test — Traffic Flow API, Not fixed here, Results (this sandbox; single uvicorn worker, synthetic feed, mock model), Run it

### Community 217 - "CLAUDE.md — Ledger Hound"
Cohesion: 0.40
Nodes (4): CLAUDE.md — Ledger Hound, Layering & Engineering Rules, Planning, Verified Commands

### Community 218 - "CLAUDE.md — Ledger Hound"
Cohesion: 0.40
Nodes (4): CLAUDE.md — Ledger Hound, Layering & Engineering Rules, Planning, Verified Commands

### Community 219 - "SECURITY.md — Threat Model & Defense-in-Depth for the Traffic Flow API"
Cohesion: 0.40
Nodes (5): 1. Threat Model & Mitigation Matrix, 2. Static Security Analysis & Verification, 3. Known Boundaries & Honest Limitations, Design decisions, SECURITY.md — Threat Model & Defense-in-Depth for the Traffic Flow API

### Community 220 - ".__exit__"
Cohesion: 0.40
Nodes (3): BaseException, TracebackType, Close the store. Idempotent; further use raises `sqlite3.ProgrammingError`.…

### Community 221 - "CLAUDE.md — PlateWatch"
Cohesion: 0.50
Nodes (4): CLAUDE.md — PlateWatch, Commands (run inside `platewatch/`), Planning, Rules

## Knowledge Gaps
- **344 isolated node(s):** `api-tests`, `ledger-hound`, `Bug`, `platewatch`, `opspilot` (+339 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1236 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **53 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_BaseModel` connect `_BaseModel` to `adk/tools.py`, `core/knowledge.py`, `test_core.py`, `core/telemetry.py`, `_Path`, `verify`, `test_report.py`, `Topology`, `RunFaults`, `core/report.py`, `BoundingBox`, `ReportStore`, `InvestigationReport`, `build_app`, `opspilot/api.py`, `test_analysis.py`, `p2p_api/app.py`, `test_heldout_rules.py`, `test_adk_contract.py`, `findings.py`, `PlateStore`, `Evidence`, `PlatePipeline`, `LiveBrain`, `SegmentInfo`, `schemas.py`, `test_discovery_and_oracle.py`, `cost.py`, `opspilot/config.py`, `metrics_from_counters`?**
  _High betweenness centrality (0.295) - this node is a cross-community bridge._
- **Why does `_Path` connect `_Path` to `adk/tools.py`, `test_cost.py`, `ApiClient`, `LLMSettings`, `dspy_opt.py`, `BoundingBox`, `InvalidArgument`, `ReportStore`, `test_replay.py`, `test_eval_repetitions.py`, `normalize_plate`, `test_heldout_rules.py`, `judge.py`, `PlateStore`, `AlertStore`, `_BaseModel`, `PlatePipeline`, `Embedder`, `test_platewatch.py`, `tests/conftest.py`?**
  _High betweenness centrality (0.177) - this node is a cross-community bridge._
- **Why does `verify()` connect `verify` to `findings.py`, `core/report.py`, `Evidence`, `_BaseModel`, `opspilot/core/security.py`, `test_verification.py`, `test_heldout_rules.py`, `test_report.py`, `RunFaults`, `AGENTS.md: AGENTS.md — OpsPilot AI & Agent System Workspace`, `deterministic.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `create_app()` (e.g. with `test_approve_skips_gl_bug_no_gl_entry()` and `test_double_pay_bug_posts_twice()`) actually correct?**
  _`create_app()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Are the 44 inferred relationships involving `Settings` (e.g. with `build_root_agent()` and `incident_analyst()`) actually correct?**
  _`Settings` has 44 INFERRED edges - model-reasoned connections that need verification._
- **Are the 41 inferred relationships involving `ApiClient` (e.g. with `_target()` and `Adversary`) actually correct?**
  _`ApiClient` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Are the 39 inferred relationships involving `Evidence` (e.g. with `IntakeAgent` and `_suspicious()`) actually correct?**
  _`Evidence` has 39 INFERRED edges - model-reasoned connections that need verification._