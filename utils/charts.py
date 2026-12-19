"""Funções que montam os gráficos Plotly do dashboard (recebem um DataFrame de vendas)."""
import pandas as pd
import plotly.graph_objects as go

from utils.styles import PALETTE, chart_layout


def revenue_by_month(df: pd.DataFrame) -> go.Figure:
    # Agrupa por período (ano-mês) para manter a ordem cronológica correta
    monthly = df.groupby(df["data_venda"].dt.to_period("M"))["total"].sum()
    fig = go.Figure(go.Scatter(
        x=monthly.index.strftime("%m/%Y"),
        y=monthly.values,
        mode="lines+markers",
        line=dict(color="#00d4ff", width=2.5),
        marker=dict(size=7, color="#00d4ff", line=dict(color="#0a0e1a", width=2)),
        fill="tozeroy",
        fillcolor="rgba(0,212,255,0.06)",
        name="Receita",
    ))
    fig.update_layout(**chart_layout(height=280))
    return fig


def top_customers(df: pd.DataFrame, n: int = 6) -> go.Figure:
    top = df.groupby("cliente")["total"].sum().sort_values().tail(n)
    fig = go.Figure(go.Bar(
        x=top.values,
        y=top.index,
        orientation="h",
        marker=dict(
            color=list(top.values),
            colorscale=[[0, "#1e2a3a"], [1, "#7b61ff"]],
            line=dict(width=0),
        ),
        text=[f"R$ {v:,.0f}" for v in top.values],
        textposition="outside",
        textfont=dict(color="#a0aec0", size=11),
    ))
    fig.update_layout(**chart_layout(
        height=280,
        xaxis=dict(showgrid=False, showticklabels=False, linecolor="rgba(0,0,0,0)",
                   range=[0, float(top.max()) * 1.3]),  # folga p/ o texto "R$ ..." não cortar
        yaxis=dict(gridcolor="rgba(0,0,0,0)", linecolor="rgba(0,0,0,0)", tickfont=dict(size=11)),
    ))
    return fig


def revenue_by_category(df: pd.DataFrame) -> go.Figure:
    cat = df.groupby("categoria")["total"].sum().reset_index()
    fig = go.Figure(go.Pie(
        labels=cat["categoria"],
        values=cat["total"],
        hole=0.62,
        marker=dict(colors=PALETTE, line=dict(color="#0a0e1a", width=3)),
        textinfo="label+percent",
        textfont=dict(size=11, color="#a0aec0"),
        hovertemplate="<b>%{label}</b><br>R$ %{value:,.2f}<extra></extra>",
    ))
    fig.add_annotation(
        text=f"R$ {cat['total'].sum():,.0f}",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=15, color="#e2e8f0", family="Inter"),
    )
    fig.update_layout(**chart_layout(height=320, showlegend=True))
    return fig


def top_products(df: pd.DataFrame, n: int = 10) -> go.Figure:
    top = (
        df.groupby("produto")["total"].sum()
        .sort_values(ascending=False).head(n).reset_index()
    )
    fig = go.Figure(go.Bar(
        x=top["produto"],
        y=top["total"],
        marker=dict(
            color=list(top["total"]),
            colorscale=[[0, "#7b61ff"], [0.5, "#00d4ff"], [1, "#00d4aa"]],
            line=dict(width=0),
        ),
        text=[f"R$ {v:,.0f}" for v in top["total"]],
        textposition="outside",
        textfont=dict(color="#a0aec0", size=10),
    ))
    fig.update_layout(**chart_layout(
        height=320,
        xaxis=dict(tickangle=-35, tickfont=dict(size=9)),
    ))
    return fig
