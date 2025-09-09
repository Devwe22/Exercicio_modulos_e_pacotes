# Módulo 07 | Python: Programação Orientadaa Objetos

# Google colab

!pip install wget==3.2 pandas==1.1.5 seaborn==0.11.1 matplotlib

import wget
import zipfile
import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

print('--- Preparando o ambiente ---')

print('Baixando dados...')
wget.download(
    url='https://archive.ics.uci.edu/ml/machine-learning-databases/' +
        '00312/dow_jones_index.zip',
    out='./dados.zip'
)

print('Descompactando dados...')
with zipfile.ZipFile('./dados.zip', 'r') as fp:
    fp.extractall('./dados')

print('Renomeando arquivo de dados...')
os.rename('./dados/dow_jones_index.data', './dados/dow_jones_index.csv')

print('Ambiente preparado com sucesso!')

print('\n--- Processando dados com Pandas ---')

df = pd.read_csv('./dados/dow_jones_index.csv')
print('DataFrame carregado. Primeiras 5 linhas:')
print(df.head())

df_mcd = df[df['stock'] == 'MCD'].copy()
df_mcd = df_mcd[['date', 'open', 'high', 'low', 'close']].copy()

for col in ['open', 'high', 'low', 'close']:
    df_mcd[col] = df_mcd[col].apply(
        lambda value: float(value.split(sep='$')[-1])
    )
print('\nDados do MCD processados. Tipos de dados atualizados:')
print(df_mcd.dtypes)

print('\nProcessando dados da Coca-Cola (KO)...')
df_ko = df[df['stock'] == 'KO'].copy()
df_ko = df_ko[['date', 'open', 'high', 'low', 'close']].copy()

for col in ['open', 'high', 'low', 'close']:
    df_ko[col] = df_ko[col].apply(
        lambda value: float(value.split(sep='$')[-1])
    )
print('Dados do KO processados. Tipos de dados atualizados:')
print(df_ko.dtypes)

print('\n--- Visualizando dados com Seaborn ---')

print('Gerando gráfico para MCD...')
plt.figure(figsize=(12, 6))
plot_mcd = sns.lineplot(
    x='date',
    y='value',
    hue='variable',
    data=pd.melt(df_mcd, ['date'])
)
_ = plot_mcd.set_xticklabels(labels=df_mcd['date'], rotation=90)
plt.title('Valores de Ações do McDonald\'s (MCD) ao Longo do Tempo')
plt.xlabel('Data')
plt.ylabel('Valor da Ação ($)')
plt.tight_layout()
plt.savefig('./mcd.png')
plt.show()
print('Gráfico MCD salvo como mcd.png')

print('\nGerando gráfico para KO...')
plt.figure(figsize=(12, 6))
plot_ko = sns.lineplot(
    x='date',
    y='value',
    hue='variable',
    data=pd.melt(df_ko, ['date'])
)
_ = plot_ko.set_xticklabels(labels=df_ko['date'], rotation=90)
plt.title('Valores de Ações da Coca-Cola (KO) ao Longo do Tempo')
plt.xlabel('Data')
plt.ylabel('Valor da Ação ($)')
plt.tight_layout()
plt.savefig('./ko.png')
plt.show() 
print('Gráfico KO salvo como ko.png')

print('\n--- Análise de Insights ---')
print('Insight #1: Ambos MCD e KO mostram flutuações nos preços das ações ao longo do tempo, refletindo a dinâmica do mercado.')
print('Insight #2: É possível observar tendências de alta ou baixa em determinados períodos para ambas as empresas, indicando momentos de valorização ou desvalorização.')
print('Insight #3: Comparando os gráficos, pode-se analisar se as ações de MCD e KO se movem em direções semelhantes ou opostas, o que pode indicar correlação ou divergência no desempenho.')