# FitPilot AI

A Streamlit fitness guidance app using Groq chat completions and SQLite workout logging.

## Setup (macOS)

```bash
cd FitPilot-AI
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your Groq API key. Then run:

```bash
streamlit run app.py
```

The app uses `llama-3.3-70b-versatile` by default. If that model is not enabled for your Groq account, set `GROQ_MODEL` in `.env` to a model currently available in your Groq console.

## Notes

- `.env` is ignored by Git. Never commit API keys.
- Workout history is stored locally in `fitpilot.db`.
- This app provides general fitness education, not diagnosis or treatment.
- `assets/fitness_logo.png` is intentionally not included; add your own logo if desired.
