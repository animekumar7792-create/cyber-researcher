# 🛡️ AI Cyber Research Agent
A professional, asynchronous multi-agent system built on Arch Linux for rapid CVE analysis.

## 🚀 Features
- **Asynchronous Orchestration**: Utilizes Python's `asyncio` for high-concurrency tasks.
- **Multi-Agent Architecture**: Separate "Search" and "Analyst" agents for modularity.
- **Enterprise Caching**: SQLite-backed local cache to optimize API costs.
- **Robust Testing**: 100% pass rate on core logic using `pytest-asyncio`.
- **Modern UI**: Terminal feedback powered by `Rich`.

## 🛠️ Installation
1. `python -m venv myenv`
2. `source myenv/bin/activate`
3. `pip install -r requirements.txt`
4. `python -m src.main "CVE-2025-55182"`

## 📊 Architecture
[Search Agent] -> (SQLite Cache) -> [Analyst Agent (Gemini 1.5)] -> [Markdown Report]
