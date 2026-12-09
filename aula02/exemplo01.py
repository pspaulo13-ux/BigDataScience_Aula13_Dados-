import pandas as pd

#recebendo os dados

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')#Caminha para o arquivo excel
print(df_vendas.head(10))#Acessa as 10 primeiras linhas do DataFrame

print(df_vendas[['Produto', 'Faturamento Total (R$)']]) #Exibe as colunas Produto e Faturamento Total (R$)

print('\n\nTotal do Faturamento:')
print(df_vendas['Faturamento Total (R$)'].sum()) #Exibe o total do faturamento

print('\n\nMaior Valor de Faturamento:')
print(f'Valor: R$ {round(df_vendas["Faturamento Total (R$)"].max(), 2)}') #Exibe o maior valor de faturamento

print('\n\nMenor Valor de Faturamento:')
print(f'Valor: R$ {round(df_vendas["Faturamento Total (R$)"].min(), 2)}') #Exibe o menor valor de faturamento

print('\n\nMédia do Faturamento:')
print(f'Valor: R$ {round(df_vendas["Faturamento Total (R$)"].mean(), 2)}') #Exibe a média do faturamento

print('\n\nProdutos com nível de satisfação alto:')
print(df_vendas[df_vendas['Satisfacao'] == 'ALTO']) #Exibe os produtos com nível de satisfação alto