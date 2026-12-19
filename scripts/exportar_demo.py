"""Exporta as vendas do MySQL para data/demo/vendas_demo.csv (dados da demo online).

Rodar na raiz do projeto:
    python -m scripts.exportar_demo
    python -m scripts.exportar_demo --anonimizar   # troca nomes por "Cliente 01", "Cliente 02"...

Depois faça commit do CSV: ele é o que a demo na nuvem usa no lugar do MySQL.
"""
import argparse

from utils.database import DEMO_CSV, get_engine, load_sales


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--anonimizar", action="store_true", help="oculta os nomes dos clientes")
    args = parser.parse_args()

    df = load_sales(get_engine())
    if args.anonimizar:
        nomes = {nome: f"Cliente {i:02d}" for i, nome in enumerate(sorted(df["cliente"].unique()), 1)}
        df["cliente"] = df["cliente"].map(nomes)

    DEMO_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DEMO_CSV, index=False)
    print(f"{len(df)} vendas exportadas para {DEMO_CSV}")


if __name__ == "__main__":
    main()
