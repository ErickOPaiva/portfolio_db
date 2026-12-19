"""Dashboard de BI de vendas. Rodar com:  streamlit run dashboard.py"""
import pandas as pd
import streamlit as st

from utils import charts
from utils.database import db_configured, get_engine, load_demo_sales, load_sales
from utils.styles import APP_ICON, APP_NAME, APP_SUBTITLE, CSS, metric_card

st.set_page_config(
    page_title=APP_NAME,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(CSS, unsafe_allow_html=True)


@st.cache_resource
def engine():
    return get_engine()


@st.cache_data(ttl=300)  # recarrega do banco a cada 5 minutos
def sales() -> pd.DataFrame:
    return load_sales(engine())


demo_mode = not db_configured()
if demo_mode:
    df_raw = load_demo_sales()
else:
    try:
        df_raw = sales()
    except Exception as exc:  # banco desligado, senha errada etc.
        st.error(f"Não foi possível carregar os dados do MySQL: {exc}")
        st.stop()

if df_raw.empty:
    st.warning("Nenhuma venda encontrada no banco de dados.")
    st.stop()

# ---------- Sidebar / filtros ----------
with st.sidebar:
    st.markdown(f"### {APP_ICON} {APP_NAME}")
    st.markdown("---")
    st.markdown("**Filtros**")
    sel_categoria = st.selectbox("Categoria", ["Todas"] + sorted(df_raw["categoria"].unique()))
    sel_cliente = st.selectbox("Cliente", ["Todos"] + sorted(df_raw["cliente"].unique()))
    st.markdown("---")
    if demo_mode:
        st.info("Modo demonstração: dados de exemplo (CSV). Localmente o app lê do MySQL.")
    st.caption("Portfolio ADS · v2.0")

df = df_raw.copy()
if sel_categoria != "Todas":
    df = df[df["categoria"] == sel_categoria]
if sel_cliente != "Todos":
    df = df[df["cliente"] == sel_cliente]

if df.empty:
    st.info("Nenhuma venda para esse filtro. Tente outra combinação.")
    st.stop()

# ---------- Cabeçalho e KPIs ----------
st.markdown(f"""
<div class="dash-header">
    <p class="dash-title">⚡ {APP_NAME}</p>
    <p class="dash-subtitle">{APP_SUBTITLE}</p>
</div>
""", unsafe_allow_html=True)

ticket_medio = df["total"].sum() / df["venda_id"].nunique()
kpis = [
    ("Receita Total",   f"R$ {df['total'].sum():,.2f}", "acumulado"),
    ("Pedidos",         str(len(df)),                   "transações"),
    ("Clientes Ativos", str(df["cliente"].nunique()),   "compradores"),
    ("Ticket Médio",    f"R$ {ticket_medio:,.2f}",      "por pedido"),
    ("Categorias",      str(df["categoria"].nunique()), "segmentos"),
]
for col, (label, value, caption) in zip(st.columns(5), kpis):
    col.markdown(metric_card(label, value, caption), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------- Gráficos ----------
col_a, col_b = st.columns([3, 2])
with col_a:
    st.markdown('<p class="section-title">Receita Mensal</p>', unsafe_allow_html=True)
    st.plotly_chart(charts.revenue_by_month(df), width="stretch")
with col_b:
    st.markdown('<p class="section-title">Top Clientes</p>', unsafe_allow_html=True)
    st.plotly_chart(charts.top_customers(df), width="stretch")

col_c, col_d = st.columns(2)
with col_c:
    st.markdown('<p class="section-title">Receita por Categoria</p>', unsafe_allow_html=True)
    st.plotly_chart(charts.revenue_by_category(df), width="stretch")
with col_d:
    st.markdown('<p class="section-title">Top 10 Produtos</p>', unsafe_allow_html=True)
    st.plotly_chart(charts.top_products(df), width="stretch")

# ---------- Tabela ----------
st.markdown('<p class="section-title">Histórico de Transações</p>', unsafe_allow_html=True)
df_display = (
    df[["data_venda", "cliente", "produto", "categoria", "quantidade", "preco", "total"]]
    .sort_values("data_venda", ascending=False)
    .rename(columns={
        "data_venda": "Data", "cliente": "Cliente", "produto": "Produto",
        "categoria": "Categoria", "quantidade": "Qtd",
        "preco": "Preço (R$)", "total": "Total (R$)",
    })
)
df_display["Data"] = df_display["Data"].dt.strftime("%d/%m/%Y")
st.dataframe(
    df_display.style
        .format({"Preço (R$)": "R$ {:,.2f}", "Total (R$)": "R$ {:,.2f}"})
        .background_gradient(subset=["Total (R$)"], cmap="Blues"),
    width="stretch",
    height=350,
)
