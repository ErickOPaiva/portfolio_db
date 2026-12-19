# 📊 portfolio_db — Dashboard de BI para vendas

Dashboard de Business Intelligence para vendas de componentes e periféricos gamer, com dados em MySQL e visualização interativa em Streamlit + Plotly.

🔗 **Demo online:** _(cole aqui o link do Streamlit Cloud depois do deploy)_

![Dashboard](docs/dashboard.png)

## Funcionalidades
- KPIs: receita total, pedidos, clientes ativos, ticket médio e categorias
- Gráficos: receita mensal, top clientes, receita por categoria e top 10 produtos
- Filtros por categoria e cliente
- Tabela de histórico de transações
- Scripts de análise que exportam relatórios em CSV/Excel
- **Modo demonstração:** sem credenciais do MySQL, o app usa um CSV de exemplo (é o que roda na demo online)

## Tecnologias
Python · MySQL · Streamlit · Plotly · pandas · SQLAlchemy

## Estrutura
```
portfolio_db/
├── dashboard.py            # app Streamlit (ponto de entrada)
├── utils/
│   ├── database.py         # conexão MySQL (.env), consulta de vendas e modo demo
│   ├── charts.py           # gráficos Plotly
│   └── styles.py           # tema/CSS e layout dos gráficos
├── scripts/
│   ├── analise_vendas.py   # análise + exportação de relatórios
│   ├── consulta_basica.py  # consulta simples ao banco
│   └── exportar_demo.py    # gera o CSV da demo a partir do MySQL
├── data/
│   ├── demo/               # vendas_demo.csv (dados da demo online)
│   └── exports/            # relatórios gerados (ignorado no Git)
├── docs/                   # imagens
├── .env.example            # modelo das credenciais
└── requirements.txt
```

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
```

**Sem MySQL (modo demo):** `python -m streamlit run dashboard.py` — usa `data/demo/vendas_demo.csv`.

**Com MySQL:** copie `.env.example` para `.env`, preencha usuário/senha/banco e rode o mesmo comando.

Scripts (a partir da raiz do projeto):
```bash
python -m scripts.analise_vendas
python -m scripts.exportar_demo --anonimizar
```

## Banco de dados
Tabelas usadas: `clientes`, `produtos`, `categorias`, `fornecedores` e `vendas`.
O dashboard cruza `vendas` com `clientes`, `produtos` e `categorias`.

## Segurança
As credenciais ficam só no `.env`, que está no `.gitignore`. Nunca versione senhas.
