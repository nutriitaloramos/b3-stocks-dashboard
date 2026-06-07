# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Idioma

Sempre se comunique com o usuário em **português brasileiro (pt-BR)**. Isso inclui todas as respostas, explicações, perguntas, resumos e mensagens de status.

## Running the app

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture

This is a single-page Streamlit dashboard tracking B3 stocks (PETR4, ITUB4, VALE3) for 2025, split across three modules:

- **`data.py`** — data layer. Fetches prices and volume from Yahoo Finance via `yfinance`, exposes `TICKERS` and `COLORS` dicts, and computes metrics. Results are cached with `@st.cache_data(ttl=3600)` to avoid redundant API calls.
- **`charts.py`** — chart layer. Pure functions that accept DataFrames and return Plotly `Figure` objects (price line, cumulative returns, volume bars, correlation heatmap). No side effects.
- **`app.py`** — UI layer. Wires sidebar date pickers to `data.py` calls, then renders metric cards and charts from `charts.py` via Streamlit.

`TICKERS` and `COLORS` in `data.py` are the single source of truth for which stocks are tracked and their brand colors. Adding a new ticker means updating both dicts there — no other file needs to change.

## GitHub

Repository: https://github.com/nutriitaloramos/b3-stocks-dashboard

Every file edit or write made by Claude Code is automatically committed and pushed to GitHub via a PostToolUse hook configured in `.claude/settings.json`. The commit message is `Auto-update: YYYY-MM-DD HH:MM:SS`. No manual `git push` is needed after Claude makes changes.
