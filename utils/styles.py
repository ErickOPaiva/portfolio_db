"""Tema visual do dashboard: CSS, paleta e layout padrão dos gráficos."""
import copy

APP_NAME = "LokiSales BI"
APP_ICON = "🃏"
APP_SUBTITLE = "Business Intelligence · Componentes & Periféricos Gamer"

PALETTE = [
    "#00d4ff", "#7b61ff", "#00d4aa", "#f6ad55", "#fc5c7d",
    "#4299e1", "#9f7aea", "#48bb78", "#ed8936", "#f56565",
]

CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#a0aec0", size=12),
    margin=dict(l=20, r=20, t=40, b=20),
    legend=dict(
        bgcolor="rgba(13,17,23,0.8)",
        bordercolor="#1e2a3a",
        borderwidth=1,
        font=dict(color="#a0aec0", size=11),
    ),
    xaxis=dict(gridcolor="#1e2a3a", linecolor="#1e2a3a", tickfont=dict(color="#4a5568")),
    yaxis=dict(gridcolor="#1e2a3a", linecolor="#1e2a3a", tickfont=dict(color="#4a5568")),
)


def chart_layout(**overrides) -> dict:
    """Layout padrão + ajustes. Eixos (xaxis/yaxis) são mesclados, não substituídos.

    Evita o erro "multiple values for keyword argument 'xaxis'" que acontece
    ao fazer update_layout(**CHART_LAYOUT, xaxis=...).
    """
    cfg = copy.deepcopy(CHART_LAYOUT)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(cfg.get(key), dict):
            cfg[key].update(value)
        else:
            cfg[key] = value
    return cfg


def metric_card(label: str, value: str, caption: str) -> str:
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-delta">{caption}</div>
    </div>
    """


CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .block-container { padding: 2rem 3rem; }
    .dash-header {
        background: #0d1117; border: 1px solid #1e2a3a; border-radius: 16px;
        padding: 2rem 2.5rem; margin-bottom: 2rem;
    }
    .dash-title {
        font-size: 2rem; font-weight: 700;
        background: linear-gradient(90deg, #00d4ff, #7b61ff);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;
    }
    .dash-subtitle { color: #4a5568; font-size: 0.9rem; margin: 0.3rem 0 0; }
    .metric-card {
        background: #0d1117; border: 1px solid #1e2a3a; border-radius: 12px;
        padding: 1.5rem; position: relative; overflow: hidden;
    }
    .metric-card::before {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
        background: linear-gradient(90deg, #00d4ff, #7b61ff);
    }
    .metric-label {
        color: #4a5568; font-size: 0.72rem; font-weight: 600;
        text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.5rem;
    }
    .metric-value {
        color: #e2e8f0; font-size: 1.8rem; font-weight: 700;
        line-height: 1; margin-bottom: 0.3rem;
    }
    .metric-delta { color: #00d4aa; font-size: 0.78rem; font-weight: 500; }
    .section-title {
        color: #a0aec0; font-size: 0.72rem; font-weight: 600;
        text-transform: uppercase; letter-spacing: 0.1em;
        margin-bottom: 1rem; padding-bottom: 0.5rem; border-bottom: 1px solid #1e2a3a;
    }
    [data-testid="stSidebar"] { background: #0d1117; border-right: 1px solid #1e2a3a; }
    [data-testid="stSidebar"] * { color: #a0aec0 !important; }
    #MainMenu, footer, header { visibility: hidden; }
    [data-testid="stDecoration"] { display: none; }
</style>
"""
