# Blood Work Analyzer

A Streamlit web app that takes a pasted blood test report, sends it to an LLM (Google Gemini via LangChain) in two chained stages, and returns a plain-language health summary plus a practical Indian diet plan.

Built while learning agentic AI / LLM app development on the CodeBasics Agentic AI course.

![App screenshot](screenshot1.png)

![App screenshot](screenshot2.png)


## What it does

1. Paste a blood work report (with reference ranges) into the text box.
2. Click **Analyze**.
3. **Stage 1** — an extraction prompt asks the LLM to classify every test value as HIGH / LOW / NORMAL against the report's own reference ranges.
4. **Stage 2** — a second prompt feeds that classified list to the LLM again, asking for a short plain-English health summary and a practical Indian diet plan (foods to eat more of / avoid).
5. The response is split and displayed in two scrollable panels.

## Tech stack

- Python 3.14
- [Streamlit](https://streamlit.io/) — the web UI
- [LangChain](https://www.langchain.com/) (`langchain-google-genai`, `langchain-groq`) — LLM integration
- Google Gemini (primary model) / Groq (explored in the practice notebook)
- `python-dotenv` — loads API keys from a local `.env` file
- [`uv`](https://docs.astral.sh/uv/) — dependency management

## Project structure

```
1_simple_llm_calling/     practice notebook: basic LLM calls, temperature, Groq models
2_health_analysis/
  bloodwork.txt           sample fake blood report used for testing
  blood_work_analysis.ipynb   prototyping notebook
  streamlit_app/app.py    the actual app — run this
```

## Setup & running locally

1. Clone this repo and `cd` into it.
2. Install dependencies with `uv`:
   ```bash
   uv sync
   ```
3. Copy `.env.example` to `.env` and fill in your own API key(s):
   ```bash
   cp .env.example .env
   ```
   Get a free Gemini API key at [Google AI Studio](https://aistudio.google.com/).
4. Activate the virtual environment and run the app:
```bash
   source .venv/bin/activate
   cd 2_health_analysis/streamlit_app
   streamlit run app.py
```
5. Streamlit will open the app in your browser, usually at `http://localhost:8501`.

## Notes

- This is a learning project, not a substitute for medical advice.
- The AI's health summary and diet suggestions are for educational purposes only.
