import pandas as pd
import numpy as np

#recebendo os dados
df_planilha_de_custos = pd.read_csv('./aula02/planilha_de_custos.csv')
print(df_planilha_de_custos.head())

#Preparando os Dados    
df_planilha_de_custos['Custo Total (R$)'] = (
df_planilha_de_custos['Preco de Compra (R$)'] + (df_planilha_de_custos['Preco de Compra (R$)'] * df_planilha_de_custos['Imposto (%)'] / 100) +
df_planilha_de_custos['Frete (R$)'] + df_planilha_de_custos['Taxa Operacional (R$)']
) # Essa estrutura cria uma nova coluna chamada 'Custo Total (R$)' que é calculada somando o preço de compra, o imposto, o frete e a taxa operacional.

print(df_planilha_de_custos[['Produto', 'Custo Total (R$)']])

#Numpy 

#Biblioteca Numpy é uma biblioteca de computação científica em Python que fornece suporte para arrays multidimensionais e funções matemáticas avançadas. Ela é amplamente utilizada para manipulação de dados numéricos e análise estatística.
#Biblioteca para trabalhar com calculos no Python, ela é muito utilizada para trabalhar com arrays e matrizes, além de fornecer funções matemáticas avançadas.
# Array Numpy - Ganho de performance

array_custo_total = np.array(df_planilha_de_custos['Custo Total (R$)']) # Converte a coluna 'Custo Total (R$)' do DataFrame em um array Numpy.
print(array_custo_total) # Exibe o array Numpy contendo os valores de custo total

media = np.mean(array_custo_total) # Calcula a média dos valores no array Numpy.
mediana = np.median(array_custo_total) # Calcula a mediana dos valores no array Numpy.

print(f'\n\nMédia do Custo Total: R$ {round(media, 2)}') # Exibe a média do custo total, arredondada para duas casas decimais.
print(f'\n\nMediana do Custo Total: R$ {round(mediana, 2)}') # Exibe a mediana do custo total, arredondada para duas casas decimais.

# Medidas de Posições
# Obtendo os Quartis
# |--------------|-----------------------|----------------------|------------------|
# 0             25%                     50%                    75%                100%
# Nessa estrutura, os quartis são calculados usando a função np.quantile() da biblioteca Numpy. O primeiro quartil (Q1) representa o valor abaixo do qual 25% dos dados estão localizados, o segundo quartil (Q2) é a mediana, e o terceiro quartil (Q3) representa o valor abaixo do qual 75% dos dados estão localizados.
#
q1 = np.quantile(array_custo_total, 0.25) # Calcula o primeiro quartil (25%) dos valores no array Numpy.
q2 = np.quantile(array_custo_total, 0.50) # Calcula o segundo quartil (50%) dos valores no array Numpy, que é a mediana.
q3 = np.quantile(array_custo_total, 0.75) # Calcula o terceiro quartil (75%) dos valores no array Numpy.        

print(f'\n\nQ1: {q1}')
print(f'\n\nQ2: {q2}')
print(f'\n\nQ3: {q3}')

print(f'\n\nProdutos com mais custos')
print(df_planilha_de_custos[df_planilha_de_custos['Custo Total (R$)'] > q3]) # Exibe os produtos cujo custo total é maior que o terceiro quartil (Q3), ou seja, os produtos com custos mais altos.  

print(f'\n\nProdutos com menos custos')
print(df_planilha_de_custos[df_planilha_de_custos['Custo Total (R$)'] < q1]) # Exibe os produtos cujo custo total é menor que o primeiro quartil (Q1), ou seja, os produtos com custos mais baixos. 
      