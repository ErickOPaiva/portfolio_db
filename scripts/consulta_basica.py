"""Primeira consulta ao banco (versão didática): lista clientes, produtos e gasto por cliente.

Rodar na raiz do projeto:  python -m scripts.consulta_basica
"""
import pandas as pd

from utils.database import get_engine


def main() -> None:
    engine = get_engine()

    print("=== Clientes ===")
    print(pd.read_sql("SELECT * FROM clientes", engine))

    print("\n=== Produtos ===")
    print(pd.read_sql("SELECT * FROM produtos", engine))

    relatorio = pd.read_sql("""
        SELECT c.nome AS cliente, p.nome AS produto, v.quantidade,
               v.quantidade * p.preco AS total, v.data_venda
        FROM vendas v
        JOIN clientes c ON c.id = v.cliente_id
        JOIN produtos p ON p.id = v.produto_id
        ORDER BY v.data_venda
    """, engine)
    print("\n=== Relatório de Vendas ===")
    print(relatorio)

    print("\n=== Gasto por cliente ===")
    print(relatorio.groupby("cliente")["total"].sum().reset_index(name="total_gasto"))


if __name__ == "__main__":
    main()
