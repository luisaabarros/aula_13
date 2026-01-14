# Correção do DESAFIO 1 (13/01/2026)

import pandas as pd

# Listas com categoria e quantidades totais de livros
categorias = ["Literatura Brasileira", "Literatura Estrangeira", "Ciencias", "Matematica", "Historia"]
estoque = [12, 9, 18, 14, 20]


# Lista com quantidade de livros emprestados por categoria
emprestados = [4, 2, 7, 5, 6]


# Conversão das listas em séries
estoque_total = pd.Series(estoque, index=categorias)
emprestados_series = pd.Series(emprestados, index=categorias)


# Cálculo dos livros disponíveis
disponiveis = estoque_total - emprestados_series


# Adição da nova categoria Filosofia com valor ausente
estoque_total["Filosofia"] = None
emprestados_series['Filosofia'] = None
disponiveis['Filosofia'] = None

# Filtrando categorias com mais de 5 livros disponíveis
mais_5_disponiveis = disponiveis[disponiveis > 5]


print(disponiveis)
print(mais_5_disponiveis)
# print(disponiveis[disponiveis > 5])    #Assim é mais pratico, mas o prof criou uma variavel para isso
