# CLAUDE.md — PlateWatch

PydanticAI licence-plate module: detect, read, tag, store and vector-search plates. Self-contained
(own `pyproject.toml`, `uv.lock`, tests, `platewatch.yml`); it does not use ADK. See
[README.md](README.md). Not production-ready.

## Commands (run inside `platewatch/`)

```bash
uv sync
uv run pytest                              # offline; the live test is deselected
uv run ruff check . && uv run ruff format --check .
uv run platewatch demo                     # scripted detector/OCR + mock agent
uv run platewatch serve                    # read-only GET /plates/search on 127.0.0.1:8001
PLATEWATCH_LIVE_DIR=<photos> uv run --with transformers --with torch \
  pytest -m live tests/test_platewatch_live.py -s    # needs network to huggingface.co
```

## Rules

- `src/platewatch/core/` must not import `pydantic_ai`, `torch`, `transformers` or `google`
  (`tests/test_platewatch.py` enforces it). Normalisation, tag thresholds, embedding and the store
  live there, never in prompts.
- Agent tools take no paths, URLs or SQL from the model (the inbox is fixed in `PlateDeps`); every
  plate id in agent output must have been returned by a tool (output validator).
- Detector and reader are `Protocol`s in `vision/`; Hugging Face backends import torch lazily and
  are covered only by `-m live`. Offline tests use `ScriptedVision`.
- The Hugging Face defaults have never been run against real photos; do not report accuracy for
  them until the live test has been run and its numbers recorded.
- Evaluation ground truth lives in a YAML manifest or in filenames; it is read only by
  `evaluation.py` and the CLI's `eval` branch. The pipeline and the agent must never see a
  label; `tests/test_evaluation.py::test_pipeline_never_receives_labels` enforces that.
  `core/evaluation.py` is I/O-free and holds the detection, reading and review-flag metrics;
  it reports `None` for a rate with no denominator and never stands in with `0.0`.
- `api.py` is read-only: it may reach only `PlateStore.search` and `.count`, and the database path
  comes from the process, never from a request. `serve` backs that with SQLite `mode=ro`
  (`PlateStore(..., read_only=True)`), so a write fails in the database rather than relying on
  which methods the routes call; keep both guarantees. Keep probes unauthenticated, keep
  accepted tokens stored as SHA-256 digests, and keep the refusal to bind beyond loopback
  without one. Rate limiting, per-user identity and TLS are out of scope here; say so rather
  than implying otherwise.
- Regional formats live in `core/formats.py`, one entry per region with the source URL it came
  from. Never add a pattern from memory, and never turn a format check into a rejection gate: old
  formats, personalised marks and non-car schemes are all legitimate and match nothing. A region
  whose format cannot survive normalisation is left out with a comment saying why, as Germany is.

## Planning

Plan non-trivial work with GSD → Superpowers → Ruflo as set out in [../PLANNING.md](../PLANNING.md); run every check inside this directory.
