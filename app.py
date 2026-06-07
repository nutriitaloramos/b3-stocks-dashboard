import streamlit as st
from datetime import date
from data import get_prices, get_volume, calc_returns, calc_metrics, COLORS
from charts import price_chart, returns_chart, volume_chart, correlation_heatmap

st.set_page_config(
    page_title="Ações B3 — 2025",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Dashboard de Ações — Petrobras · Itaú · Vale (2025)")

with st.sidebar:
    st.header("Período de análise")
    start_date = st.date_input(
        "Data inicial",
        value=date(2025, 1, 2),
        min_value=date(2025, 1, 2),
        max_value=date(2025, 12, 31),
    )
    end_date = st.date_input(
        "Data final",
        value=date(2025, 12, 31),
        min_value=date(2025, 1, 2),
        max_value=date(2025, 12, 31),
    )
    if start_date >= end_date:
        st.error("A data inicial deve ser anterior à data final.")
        st.stop()

    st.divider()
    st.caption("Dados via Yahoo Finance (yfinance). Valores em R$.")

with st.spinner("Buscando dados..."):
    prices = get_prices(str(start_date), str(end_date))
    volume = get_volume(str(start_date), str(end_date))

if prices.empty:
    st.warning("Nenhum dado encontrado para o período selecionado. Tente ampliar o intervalo.")
    st.stop()

returns = calc_returns(prices)
metrics = calc_metrics(prices)

# --- Cards de métricas ---
st.subheader("Resumo do Período")
cols = st.columns(len(metrics))
for i, (ticker, row) in enumerate(metrics.iterrows()):
    color = COLORS[ticker]
    delta_color = "normal"
    with cols[i]:
        st.markdown(f"**{ticker}**")
        ret = row["Retorno Total (%)"]
        sign = "+" if ret >= 0 else ""
        st.metric(
            label="Retorno Total",
            value=f"{sign}{ret:.2f}%",
            delta=f"Volatilidade: {row['Volatilidade (% a.d.)']:.2f}% a.d.",
        )
        st.caption(f"Mín: R$ {row['Mínimo (R$)']:.2f} · Máx: R$ {row['Máximo (R$)']:.2f}")

st.divider()

# --- Gráfico de cotação ---
st.plotly_chart(price_chart(prices), use_container_width=True)

# --- Gráfico de performance relativa ---
st.plotly_chart(returns_chart(returns), use_container_width=True)

# --- Volume e Correlação lado a lado ---
col_vol, col_corr = st.columns(2)
with col_vol:
    st.plotly_chart(volume_chart(volume), use_container_width=True)
with col_corr:
    st.plotly_chart(correlation_heatmap(prices), use_container_width=True)
