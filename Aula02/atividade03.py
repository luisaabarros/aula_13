# ATIVIDADE EM SALA
import pandas as pd

df = pd.read_excel('./Aula02/vendas_roupas.xlsx')
# print(df)

print(df.head(10))

print('Total de quantidades vendidas:')
print(df['Faturamento Total (R$)'].sum())

print('Valor médio por unidade:')
print(df['Faturamento Total (R$)'].mean())

print('Maior faturamento:')
print(df['Faturamento Total (R$)'].max())

print('Menor Faturamento:')
print(df['Faturamento Total (R$)'].min())

print('Produtos com nível de satisfação baixo: ')
print(df[df['Satisfação'] == 'Baixo'])