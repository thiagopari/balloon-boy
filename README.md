# Balloon Boy

Balloon Boy is a desktop LLM agent I built as a personal project (Oct 2025 – Feb 2026). For each message it picks either a local model or a hosted one, calls tools, and remembers past conversations and facts about the user.

## What's in it
- **Model routing** (`agent/router.py`): a complexity score sends each message to a local model through Ollama or to a hosted API model (OpenAI or Anthropic).
- **Tools** (`tools/manager.py`):
  - current date, web and news search (DuckDuckGo through `ddgs`), and URL fetch (requests + BeautifulSoup);
  - tailored resume generation (LaTeX to PDF with `pdflatex`);
  - **browser control** with Selenium: open a page, search the web, search YouTube (`tools/selenium_browser.py`);
  - **code execution**: the model writes Python, which runs in a subprocess in a scratch folder with a 60-second timeout (`tools/code_executor.py`). There's no sandbox, so it's for local use only;
  - **vision-based computer control**: it draws a coordinate grid on a screenshot, GPT-4o picks where to act, and pyautogui clicks or types (`tools/computer_control.py`, `tools/screenshot_grid.py`).
- **Hybrid mode** (`agent/orchestrator_tools_hybrid.py`): Qwen 2.5 7B on Ollama, falling back to GPT-4o-mini.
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
