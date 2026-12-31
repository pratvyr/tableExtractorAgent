# Table Extractor Agent

Extracts Markdown/CSV tables from documents, infers column types, and profiles numeric columns.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "columns": {
    "sensor": {
      "type": "str",
      "missing": 0
    },
    "price": {
      "type": "int",
      "missing": 1,
      "min": 349.0,
      "max": 499.0,
      "mean": 424.0
    },
    "launched": {
      "type": "date",
      "missing": 0
    }
  },
  "rows": 3,
  "audit": [
    "types inferred from all rows"
  ]
}
```

## Files

- `table_extractor_agent.py` — core logic
- `main.py` — CLI
- `sample_table.md` — sample input
- `tests/test_table_extractor_agent.py` — unit tests (8 passing)
- `REPORT.md` — build report
