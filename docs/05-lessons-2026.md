# 05 — What I'd do differently 6 years later

🇫🇷 *[`05-lessons-2026.fr.md`](05-lessons-2026.fr.md)*

> This document is the bridge between the 2020 bench (still in production at the customer site) and what I'm building in my home AI hardware lab in 2026 ([ENYOLAB](https://github.com/enyolanev-bit)). It's honest about the **3 structural gaps** of 2020 that I see now — gaps that are not flaws of the 20-year-old engineer but questions you only learn to ask after a few years of field experience.

---

## Gap #1 — I never measured the gain

**What happened in 2020 :** the spec said *"reduce test time."* Baseline : **3 h 50 per unit**. Once the bench was in service, **I did not measure the actual post-deployment time**. My report's conclusion says *"durable and effective solution"* — an **unquantified** claim.

**Why this is a real problem :**
- Without a before / after measurement, the project's ROI is anecdotal.
- Impossible to defend the investment (~€500 + 2 weeks of my hours) with numbers.
- Impossible to iterate — what do you optimize if you don't know where you are ?

**What I'd do in 2026 :**
- **Instrument the bench from day 1** : per-step time sensors (a simple Pico/ESP32 that timestamps every selector position change : 0→1, 1→2, 2→0).
- Store in a queryable backend (SQLite locally, more than enough).
- Compute average step duration × N units → publish the delta weekly.
- Without measurement, the "reduce time" spec is just an intention. With measurement, it's a **traceable commitment**.

---

## Gap #2 — The data was inert

**What happened in 2020 :** the Fluke generated a **PDF report** per tested unit. We saved it in **a folder on the workshop PC**. We **printed only the first page** (the pass/fail summary), which went into the archive binder.

This data was therefore :
- ❌ Not queryable (searching "all units from supplier X tested between January and March" = impossible without opening each PDF).
- ❌ Not aggregated (impossible to see drift : "are motors from this batch leaking more than others ?").
- ❌ Not correlated (no link between the electrical report and the pneumatic report, nor with the assembly tracking sheet).
- ❌ Not usable for **predictive maintenance** or **proactive service**.

**Why I didn't see it at 20 :** because **in a BTS you learn to make a system work**, not to ask *"what do I do with the data this system produces ?"*. That question comes after several years of service / data experience, and after seeing real cases where predictive maintenance would have saved weeks of diagnosis.

**What I'd do in 2026 :**
- The Fluke report doesn't go into a PC folder, it goes into a **structured database** : `(date, unit_serial, technician, test_type, max_leakage_current, test_duration, result, anomalies)`.
- A **file watcher** (Python, 50 lines) monitors the Fluke output folder, parses the PDF as soon as it appears, INSERTs into the database.
- A **lightweight dashboard** (Streamlit or Grafana) shows : pass/fail rate per supplier batch, leakage current drift over time, MTBF per variant.
- For a customer complaint : *"which test was passed on SN 124567 ?"* → **3 seconds of SQL query** instead of an hour of archive archaeology.

This is exactly what I'm building in my current home lab : **SCPI multimeter** (OWON XDM1041), **scriptable USB oscilloscope** (Hantek 6022BE), **sigrok logic analyzer**, **micro USB camera**, and an **AI agent** that reads all of this in real time and writes in structured form. The difference from 2020 : the data is **never dead again**.

---

## Gap #3 — The spec was not version-controlled

**What happened in 2020 :** the APTE spec lived in a **Word file** (probably lost by now). The test procedure existed on **paper**. The assembly tracking sheet same. No versioning, no history, no trail of evolution.

**Consequences :**
- If someone wants to build a similar bench in another company → they have to reinvent everything.
- If the procedure evolves (new unit variant) → impossible to know who changed what and when.
- If someone wants to critique the spec → no shared baseline.

**What I do in 2026 :**
- **Everything in Git** : APTE spec, test procedure, bench schematic, assembly sheet, BOM. Every change = a commit with a reason.
- **Reusable templates** : the APTE method itself is extracted into [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit), public, MIT.
- **Case studies** : this `banc-test-2020` repo is exactly that — the spec retro-documented and version-controlled, anonymized, shared publicly.

---

## The red thread : 2020 → 2026

| 2020 | 2026 |
|---|---|
| A bench that **measures** | A bench that **measures AND stores in structured form** |
| PDF report in a desktop folder | Data in a queryable backend + dashboard |
| Paper procedure in a binder | Git-versioned procedure, executed step-by-step by script |
| Handwritten assembly sheet | Version-controlled `pieces.csv` + auto barcode scan (in progress) |
| Lost Word spec | Spec in a public repo (`apte-toolkit` + `banc-test-2020`) |
| Fixed bench in a workshop | Instrumented bench + camera + AI agent driving it |
| Test = an isolated human action | Test = a feedback loop : data → insights → upstream decisions (suppliers, batches, drift) |

Same **approach** — rigorously validating a physical system — but with the **data + AI layer** that turns a tool into a learning system.

---

## What 20-year-old me dreamed of without knowing it

When I re-read my 2020 report with 2026 eyes, I see a young engineer who got **80 % of the work right** (solid functional analysis, clever design with the 3-position selector, clean reclaimed integration, delivered to production) and who **didn't yet have the mental tools** to imagine the remaining 20 % (data instrumentation, dashboard, version control, AI agents).

That remaining 20 % is **exactly the perimeter of ENYOLAB** today. It's not a new project — it's the natural sequel.

> **The 2020 bench is still in production. The 2026 bench will be its smarter sibling.**

---

## Resources

- Methodology repo : [`apte-toolkit`](https://github.com/enyolanev-bit/apte-toolkit)
- Home lab (ENYOLAB) : *coming public — in private incubation for now*
- Code-resident agent `nestor` : *coming public*
- Vision fault detection `argos` : *coming public*

If you're reading this and you work on a workshop test bench (medical, industrial, hardware), I'd like to talk. Twitter / mail soon.
