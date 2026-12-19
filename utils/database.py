"""Conexão com o MySQL e consulta principal de vendas.

As credenciais vêm do arquivo .env (veja .env.example); nada de senha no código.
"""
import os
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

ROOT = Path(__file__).resolve().parent.parent
DEMO_CSV = ROOT / "data" / "demo" / "vendas_demo.csv"

load_dotenv(ROOT / ".env")

SALES_QUERY = """
    SELECT
        v.id                    AS venda_id,
        c.nome                  AS cliente,
        p.nome                  AS produto,
        cat.nome                AS categoria,
        p.preco,
        v.quantidade,
        p.preco * v.quantidade  AS total,
        v.data_venda
    FROM vendas v
    JOIN clientes   c   ON v.cliente_id   = c.id
    JOIN produtos   p   ON v.produto_id   = p.id
    JOIN categorias cat ON p.categoria_id = cat.id
    ORDER BY v.data_venda
"""


def _env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None:
        raise RuntimeError(
            f"Variável {name} não definida. Copie .env.example para .env e preencha."
        )
    return value


def get_engine() -> Engine:
    """Cria o engine do SQLAlchemy a partir das variáveis do .env."""
    user = _env("DB_USER")
    password = quote_plus(_env("DB_PASSWORD"))  # protege caracteres como @ e #
    host = _env("DB_HOST", "localhost")
    port = _env("DB_PORT", "3306")
    name = _env("DB_NAME", "portfolio_db")
    url = f"mysql+mysqlconnector://{user}:{password}@{host}:{port}/{name}"
    return create_engine(url, pool_pre_ping=True)


def load_sales(engine: Engine) -> pd.DataFrame:
    """Retorna todas as vendas já com cliente, produto, categoria e total."""
    df = pd.read_sql(SALES_QUERY, engine)
    df["data_venda"] = pd.to_datetime(df["data_venda"])
    return df


def db_configured() -> bool:
    """True se há credenciais do MySQL (no .env local ou nos Secrets da nuvem)."""
    return bool(os.getenv("DB_USER") and os.getenv("DB_PASSWORD"))


def load_demo_sales() -> pd.DataFrame:
    """Vendas de exemplo (CSV do repositório) — usado quando não há MySQL, como na demo online."""
    df = pd.read_csv(DEMO_CSV, parse_dates=["data_venda"])
    return df
