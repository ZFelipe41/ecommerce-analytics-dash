import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# 1. Ler o dataframe
df = pd.read_csv('ecommerce_estatistica (1).csv')

# Criar lista de categorias para o filtro
lista_categorias = df['Marca'].unique() # Mude para 'Gênero' ou outra se preferir
options = [{'label': cat, 'value': cat} for cat in lista_categorias]

# 2. Iniciar aplicação Dash
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1('Dashboard de E-commerce Avançado'),
    
    html.Div('Selecione as Marcas:'),
    dcc.Checklist(
        id='filtro-categoria',
        options=options,
        value=[lista_categorias[0]], # Valor inicial
        inline=True
    ),

    dcc.Graph(id='grafico-histograma'),
    dcc.Graph(id='grafico-3d')
])

# 3. Lógica de Interatividade (Callback)
@app.callback(
    [Output('grafico-histograma', 'figure'),
     Output('grafico-3d', 'figure')],
    [Input('filtro-categoria', 'value')]
)
def atualizar_graficos(selecao_categoria):
    # Filtrar o banco de dados conforme a seleção do usuário
    filtro_df = df[df['Marca'].isin(selecao_categoria)]
    
    # Criar Gráfico 1: Histograma
    fig1 = px.histogram(filtro_df, x='Qtd_Vendidos', title='Distribuição de Vendas')
    
    # Criar Gráfico 2: Scatter 3D (como pedido pelo tutor)
    # Aqui usamos Preço, Nota e Qtd_Vendidos como os 3 eixos
    fig2 = px.scatter_3d(filtro_df, x='Preço', y='Nota', z='Qtd_Vendidos', 
                         color='Marca', title='Análise 3D: Preço vs Nota vs Vendas')
    
    return fig1, fig2

if __name__ == '__main__':
    app.run(debug=True)