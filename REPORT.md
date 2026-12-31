# Report — Table Extractor Agent

Date: 2026-12-30
Author: Prat (GitHub: pratvyr)
Batch: A4 AI agent — research/data agents

## What was built

Extracts Markdown/CSV tables from documents, infers column types, and profiles numeric columns.

Core logic lives in `table_extractor_agent.py` with a thin CLI in `main.py`. Sample input is
in `sample_table.md`.

## Design choices

- Standard library only; runs fully offline.
- Mock corpus/LLM behaviour by default — no API keys, no network calls.
- Approval gate before any outward action (alert/publish) where applicable.
- Audit entries are included in the output of every run.

## Verification

- Demo: `python3 main.py --demo` exited 0; output captured verbatim in README.
- Tests: `python3 -m unittest discover -s tests -v` — 8 tests, result: PASS.

## Limitations

Heuristics are intentionally transparent rather than ML-based; swapping the
mock data for a real corpus/API is the natural next step.
