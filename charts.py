import pandas as pd
import plotly.graph_objects as go
from data import COLORS


def price_chart(prices: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in prices.columns:
        fig.add_trace(go.Scatter(
            x=prices.index,
            y=prices[col],
            name=col,
            line=dict(color=COLORS[col], width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>R$ %{y:.2f}<extra>%{fullData.name}</extra>",
        ))
    fig.update_layout(
        title="Cotação — Preço de Fechamento (R$)",
        yaxis_title="Preço (R$)",
        xaxis_title="",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        template="plotly_white",
        height=420,
    )
    return fig


def returns_chart(returns: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in returns.columns:
        fig.add_trace(go.Scatter(
            x=returns.index,
            y=returns[col],
            name=col,
            line=dict(color=COLORS[col], width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>%{y:+.2f}%<extra>%{fullData.name}</extra>",
        ))
    fig.add_hline(y=0, line_dash="dot", line_color="gray", line_width=1)
    fig.update_layout(
        title="Performance Relativa — Retorno Acumulado (%)",
        yaxis_title="Retorno (%)",
        xaxis_title="",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        template="plotly_white",
        height=420,
    )
    return fig


def volume_chart(volume: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in volume.columns:
        fig.add_trace(go.Bar(
            x=volume.index,
            y=volume[col],
            name=col,
            marker_color=COLORS[col],
            opacity=0.8,
            hovertemplate="%{x|%d/%m/%Y}<br>%{y:,.0f}<extra>%{fullData.name}</extra>",
        ))
    fig.update_layout(
        title="Volume Negociado (quantidade de ações)",
        yaxis_title="Volume",
        xaxis_title="",
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        template="plotly_white",
        height=380,
    )
    return fig


def correlation_heatmap(prices: pd.DataFrame) -> go.Figure:
    daily_ret = prices.pct_change().dropna()
    corr = daily_ret.corr().round(3)
    labels = corr.columns.tolist()
    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=labels,
        y=labels,
        colorscale="RdYlGn",
        zmin=-1,
        zmax=1,
        text=corr.values,
        texttemplate="%{text:.3f}",
        hovertemplate="%{y} × %{x}<br>Correlação: %{z:.3f}<extra></extra>",
    ))
    fig.update_layout(
        title="Correlação entre Retornos Diários",
        template="plotly_white",
        height=380,
    )
    return fig
