# Montana Trip Countdown

This repo runs a Streamlit landing page for the Fielding family Montana trip countdown.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

## Test the countdown helper

```bash
python3 -m unittest test_countdown.py
```
