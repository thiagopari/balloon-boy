# Balloon Boy

Balloon Boy is a desktop LLM agent I built as a personal project (Oct 2025 – Feb 2026). For each message it picks either a local model or a hosted one, calls tools, and remembers past conversations and facts about the user.

## What's in it
- **Model routing** (`agent/router.py`): a complexity score sends each message to a local model through Ollama or to a hosted API model (OpenAI or Anthropic).
- **Tools** (`tools/manager.py`): current date, web and news search (DuckDuckGo through `ddgs`), URL fetch (requests + BeautifulSoup), and tailored resume generation (LaTeX to PDF with `pdflatex`).
- **Memory** (`memory/system.py`):
  - episodic: past conversations in ChromaDB, found by vector search;
  - semantic: facts about the user in SQLite.

## Run
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp config/.env.example config/.env   # add your own API keys
python agent/orchestrator_tools.py   # interactive CLI
```
- Optional: run Ollama locally for the local model.
- The resume tool needs `pdflatex`.
- The databases under `data/` are created on first run and aren't committed.
