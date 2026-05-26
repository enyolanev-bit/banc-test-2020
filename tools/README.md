# tools/ — what 2026-me would build to fix Gap #2

> This is the **executable demo** of the "Data was inert" gap described in [`../docs/05-lessons-2026.md`](../docs/05-lessons-2026.md).
> Runnable in 30 seconds. **Stdlib only** (no pip install).

---

## The problem (recap)

In 2020 the workshop's electrical test instrument (Fluke-class) generated a PDF report per unit, saved to a desktop folder, printed first page, archived in a binder. Result : **dead data**. Impossible to query, aggregate, correlate, or use for predictive maintenance.

## The fix demonstrated here

A minimal pipeline that turns dead reports into a living queryable store :

```
   ┌────────────────┐    ┌──────────┐    ┌──────────┐    ┌─────────────┐
   │ Fluke text     │───▶│ parser   │───▶│ SQLite   │───▶│ dashboard   │
   │ report (.txt)  │    │ (regex)  │    │ (stdlib) │    │ (CLI stats) │
   └────────────────┘    └──────────┘    └──────────┘    └─────────────┘
```

No frameworks, no install, no service to host. **One Python file demonstrates each layer.** Real-world version would replace stdin/text with a directory watcher on the Fluke's PDF output folder and add a web dashboard. The architecture is the same.

---

## Run the demo (30 seconds)

```bash
cd tools/
python3 demo.py
```

You should see :
1. 3 sample Fluke reports parsed (1 pass / 1 fail / 1 borderline).
2. Inserted into a fresh SQLite DB (`bench.db`).
3. Dashboard printing pass/fail rates, leakage drift per variant, recent fails.

That's the entire loop. ~250 lines of stdlib Python.

---

## Files

| File | Purpose |
|---|---|
| [`sample_data/`](sample_data/) | 3 simulated Fluke text reports (synthetic, no real customer data). |
| [`parser.py`](parser.py) | Parses one Fluke text report → `TestResult` dict. ~60 lines. |
| [`store.py`](store.py) | SQLite schema + `init_db()` + `insert()` + query helpers. ~70 lines. |
| [`dashboard.py`](dashboard.py) | CLI stats : pass rate, drift, fails by variant. ~70 lines. |
| [`demo.py`](demo.py) | End-to-end orchestrator. ~30 lines. |
| `requirements.txt` | (empty — stdlib only). |

---

## What's intentionally NOT here

- **No real PDF parsing.** Real Fluke instruments output PDFs ; parsing those reliably needs `pdfplumber` or vendor SDK. To keep the demo `pip install`-free, we use plain text files. The pattern is the same.
- **No web dashboard.** A real version would use Streamlit (`streamlit run dashboard.py`) or FastAPI + a frontend. The CLI version prints the same stats.
- **No file watcher.** Production version would use `watchdog` on the Fluke output folder. The demo runs once per call.

## How this connects to my home lab (ENYOLAB)

This pattern is what I'm building **for real** in [ENYOLAB](https://github.com/enyolanev-bit), with proper instruments arriving now :
- **OWON XDM1041** (SCPI multimeter, USB) → drives leakage measurement programmatically (no Fluke needed, real measurements).
- **Hantek 6022BE** (USB scope, scriptable via `sigrok`).
- **OWON SPM6053** (programmable power supply, USB).
- **Logic analyzer** (FX2-based, `sigrok`).
- All wired to **Claude Code** (AI agent) reading the bench and writing to the same kind of structured store.

The toy demo here = the same architecture, smaller scale.

## License

Same as parent repo : CC BY 4.0. Reuse freely with attribution.
