"""Análise exploratória + exportação do relatório de vendas.

Rodar na raiz do projeto:  python -m scripts.analise_vendas
Gera: data/exports/relatorio_vendas.(csv|xlsx) e docs/vendas_por_cliente.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from utils.database import get_engine, load_sales

ROOT = Path(__file__).resolve().parent.parent
EXPORTS = ROOT / "data" / "exports"
DOCS = ROOT / "docs"


def main() -> None:
    engine = get_engine()
    EXPORTS.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)

    clientes = pd.read_sql("SELECT * FROM clientes", engine)
    print("=== CLIENTES ===")
    print(clientes.describe(include="all"))
    print("\nValores nulos:\n", clientes.isnull().sum())

    relatorio = load_sales(engine).sort_values("total", ascending=False)
    print("\n=== RELATÓRIO DE VENDAS ===")
    print(relatorio)

    total_cliente = relatorio.groupby("cliente")["total"].sum().sort_values(ascending=False)
    print("\n=== TOTAL POR CLIENTE ===")
    print(total_cliente)

    total_cliente.plot(kind="bar", title="Vendas por Cliente", color="steelblue")
    plt.ylabel("Total (R$)")
    plt.tight_layout()
    plt.savefig(DOCS / "vendas_por_cliente.png", dpi=150)
    plt.close()
    print(f"\nGráfico salvo em {DOCS / 'vendas_por_cliente.png'}")

    clientes.to_csv(EXPORTS / "clientes.csv", index=False)
    clientes.to_excel(EXPORTS / "clientes.xlsx", index=False)
    relatorio.to_csv(EXPORTS / "relatorio_vendas.csv", index=False)
    relatorio.to_excel(EXPORTS / "relatorio_vendas.xlsx", index=False)
    print(f"Relatórios exportados em {EXPORTS}")


if __name__ == "__main__":
    main()
