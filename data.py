import yfinance as yf
import pandas as pd
import streamlit as st

TICKERS = {
    "Petrobras (PETR4)": "PETR4.SA",
    "Itaú (ITUB4)": "ITUB4.SA",
    "Vale (VALE3)": "VALE3.SA",
}

COLORS = {
    "Petrobras (PETR4)": "#009B3A",
    "Itaú (ITUB4)": "#003087",
    "Vale (VALE3)": "#005DAA",
}


@st.cache_data(ttl=3600)
def get_prices(start: str, end: str) -> pd.DataFrame:
    raw = yf.download(
        list(TICKERS.values()),
        start=start,
        end=end,
        auto_adjust=True,
        progress=False,
    )
    close = raw["Close"].copy()
    close.columns = [next(k for k, v in TICKERS.items() if v == col) for col in close.columns]
    close = close.dropna(how="all")
    return close


@st.cache_data(ttl=3600)
def get_volume(start: str, end: str) -> pd.DataFrame:
    raw = yf.download(
        list(TICKERS.values()),
        start=start,
        end=end,
        auto_adjust=True,
        progress=False,
    )
    vol = raw["Volume"].copy()
    vol.columns = [next(k for k, v in TICKERS.items() if v == col) for col in vol.columns]
    vol = vol.dropna(how="all")
    return vol


def calc_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Retorno acumulado (%) com base no primeiro pregão disponível."""
    return (prices / prices.iloc[0] - 1) * 100


def calc_metrics(prices: pd.DataFrame) -> pd.DataFrame:
    daily_ret = prices.pct_change().dropna()
    metrics = pd.DataFrame(index=prices.columns)
    metrics["Retorno Total (%)"] = ((prices.iloc[-1] / prices.iloc[0]) - 1) * 100
    metrics["Mínimo (R$)"] = prices.min()
    metrics["Máximo (R$)"] = prices.max()
    metrics["Volatilidade (% a.d.)"] = daily_ret.std() * 100
    return metrics.round(2)
