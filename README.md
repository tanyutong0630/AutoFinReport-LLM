# AutoFinReport-LLM

**Short description**: End-to-end framework for **automated financial reporting** with **large language models (LLMs)** — from **data ingestion** and **policy-aware narrative generation** to **XBRL-style tagging**, **human-in-the-loop review**, and **audit trails**.

> Research + engineering template for papers and production prototypes.

## Highlights
- Modular pipeline: ingestion → validation → feature store → policy-aware generation → controls → export
- Built-in governance: prompts versioning, red-teaming, risk controls, audit logs
- XBRL-like tagging via configurable schema mapping
- Offline-friendly stubs with unit tests; plug in your favorite LLM later

## Quickstart
```bash
# 1) Create environment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2) Run a dry demo with toy data (no external LLMs required)
python -m afr.cli demo --input data/sample/trial_balance.csv --out artifacts/demo

# 3) Run evaluations (offline rule-based scoring)
pytest -q
```

## Structure
```
AutoFinReport-LLM/
├─ src/afr/                  # Core library
├─ configs/                  # YAML/TOML configs
├─ data/sample/              # Toy datasets
├─ docs/                     # Design docs & research scaffolding
├─ notebooks/                # Reproducible experiments
├─ scripts/                  # Helper scripts
├─ tests/                    # Unit/integration tests
├─ .github/workflows/        # CI
└─ artifacts/                # Outputs (gitignored)
```

## Paper Tie-In
This repo supports a paper titled **"Automated Financial Reporting with Large Language Models"** with:
- Methodology scaffolding (`docs/methodology.md`)
- Evaluation plan (`docs/evaluation_plan.md`)
- Risk, ethics, and controls (`docs/governance/risk_register.md`)

## License
MIT © 2025
