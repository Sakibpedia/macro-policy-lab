# Macro & Policy Lab

**A complete offline economics application: desktop GUI, command line, batch reports.**

Inflation, labour, growth, fiscal, monetary and exchange-rate analysis in one application.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

## Why this is a full application

- **6 to 9 analytical engines in one program**, not separate scripts.
- **Desktop GUI**: choose a module, paste or load JSON, run, and save a styled HTML report.
- **Command line**: `list`, `run`, `batch`, `report` and `gui` subcommands.
- **Batch processing**: point it at a folder of JSON files and get per-file JSON plus HTML reports.
- **Self-contained reports**: inline CSS and SVG charts, no web server or external assets.
- **Offline and auditable**: every calculation lives in `src/macro_policy_lab/engines.py`.

## Modules

- `inflation_monitor` — Inflation rates, core trends, volatility and a Phillips-curve proxy.
- `labor_market_analyzer` — Wages, hours, labor share and participation diagnostics.
- `growth_accounting` — Solow decomposition of output growth into capital, labor and TFP.
- `fiscal_sustainability` — Debt dynamics, snowball effect and the primary balance needed to stabilise debt.
- `monetary_policy_sim` — Taylor-rule prescriptions and policy stance assessment.
- `exchange_rate_lab` — Purchasing-power-parity and uncovered-interest-parity benchmarks.

## Install and run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
macro-policy-lab gui
macro-policy-lab list
macro-policy-lab run inflation_monitor examples/inflation_monitor.json --report report.html
```

Windows standalone executable:

```powershell
.\dist\macro-policy-lab.exe
.\dist\macro-policy-lab.exe list
.\dist\macro-policy-lab.exe run inflation_monitor examples/inflation_monitor.json --json
```

Double-clicking the `.exe` opens the desktop application.

## Use case 1 — Analyst briefing
Open the GUI, load `examples/inflation_monitor.json`, pick the module, press **Run analysis**,
then **Save HTML report**. The report contains the numbers, an SVG chart and a
plain-language `AI analyst` interpretation suitable for a memo.

## Use case 2 — Scheduled batch reporting
Place files named `case.inflation_monitor.json` in a folder and run
`macro-policy-lab batch folder --outdir folder/reports`. Each input produces a result JSON
and an HTML report, so a weekly economic monitor can be automated with Task Scheduler.

## Use case 3 — Teaching and audit
Each engine is a short deterministic function with no hidden state. Change one input
value, rerun, and compare the report. Students and reviewers can trace every figure
back to the source formula, while the narrative line explains the economic meaning.

## Use case 4 — Research pipeline
Use `--json` on the CLI to emit structured results into a notebook or spreadsheet
builder. Combine several modules on the same dataset to cross-check an inference,
a forecast and a risk measure before writing conclusions.

## Files

- `src/macro_policy_lab/engines.py` — all analytical engines and insight generators
- `src/macro_policy_lab/analysis.py` — orchestration, batch processing, HTML/SVG reporting
- `src/macro_policy_lab/cli.py` — command line interface
- `src/macro_policy_lab/gui.py` — Tkinter desktop application
- `examples/*.json` — one runnable sample per module
- `docs/hero.png`, `docs/demo.mp4` — locally generated media
- `dist/macro-policy-lab.exe` — standalone Windows executable

## Licence

MIT. Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
