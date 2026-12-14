# Masthan's AI-QE Online Lab — Starter Repository

Welcome to the **AI Quality Engineering (QT P1 / QT P2 / QT P3)** hands-on lab repository!

## 1. Quick Start (GitHub Codespaces — Recommended)
1. Click **Use this template** -> **Open in a codespace** (or **Code** -> **Codespaces** -> **Create codespace on main**).
2. Wait ~2–3 minutes (or ~15 seconds if Prebuilds are enabled) while `.devcontainer/devcontainer.json` automatically configures Python 3.11, Node.js 20, Playwright Chromium, Bruno CLI, and all AI evaluation libraries.
3. Open `.env` in VS Code and paste your sandbox `OPENAI_API_KEY`.

## 2. Session 1 Smoke Test (Verify Your Lab)
Run these commands in the VS Code Integrated Terminal (`Ctrl + ~`):

```bash
# 1. Check installed tool versions
python --version && node --version && git --version && gh --version

# 2. Run Playwright UI & DeepEval smoke tests
pytest -v

# 3. Run Bruno API smoke test
cd tests/api_bruno && bru run --env Local
```

## 3. Repository Layout
```text
├── .devcontainer/
│   ├── devcontainer.json      # Cloud Codespaces / Docker lab definition
│   └── setup.sh               # Automated dependency & Chromium installer
├── .github/workflows/
│   └── qe-smoke.yml           # GitHub Actions CI pipeline
├── tests/
│   ├── ui/                    # Playwright Python UI tests
│   ├── api_bruno/             # Git-native Bruno API test collection (.bru)
│   ├── ai_eval/               # DeepEval / Ragas LLM evaluation tests
│   └── conftest.py            # Shared Pytest fixtures
├── .env.example               # Environment variable template (copy to .env)
├── .gitignore                 # Prevents secrets & cache files from being committed
└── requirements.txt           # Python dependencies across QT P1, P2, and P3
```
