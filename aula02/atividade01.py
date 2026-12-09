import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas)

print('\n\nUnidades Vendidas:')
print(df_vendas['Unidades Vendidas'].sum())

print('\n\nMédia de Preços dos produtos:')
print(round(df_vendas['Preco por Unidade (R$)'].mean(), 2))

print('\n\nMaior valor do Faturamento:')
print(f'Valor: R${round(df_vendas["Faturamento Total (R$)"].max(), 2)}')

print('\n\nMenor valor do Faturamento:')
print(f'Valor: R${round(df_vendas["Faturamento Total (R$)"].min(), 2)}')

print('\n\nProdutos com nível de satisfação baixo:')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

print('\n\nProdutos com Faturamento acima da média:')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > df_vendas['Faturamento Total (R$)'].mean()])