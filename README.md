# O que ele faz?
1. A aplicação filtra dados de vendas em tempo real. Você escolhe as marcas que quer analisar e os gráficos se ajustam na hora.
2. Histograma: Pra ver o que está saindo mais do estoque.
3. Visão 3D: Um gráfico espacial maneiro que mostra a relação entre Preço, Nota dos clientes e Vendas.
## O que usei 
Python 
Pandas para organizar a bagunça dos dados.
Dash & Plotly para criar a mágica da interatividade.
### Como rodar na sua máquina
1. Instale as bibliotecas: pip install dash pandas plotly
(Se o pip der erro, tenta python -m pip install dash pandas plotly, que resolve).

2. Deixe o arquivo ecommerce_estatistica(1).csv na mesma pasta do código.

3. Roda o script:bash
python index.py

4. Abre o navegador em http://127.0.0.1:8050/e pronto!