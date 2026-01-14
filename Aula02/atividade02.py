import pandas as pd

data = {
    'Nome': ['Maria', 'Joao', 'Isabela'],
    'Idade': [20, 42, 39],
    'Gênero': ['F', 'M', 'F'],
    'Altura': [1.65, 1.74, 1.8]
}

print(data)
df = pd.DataFrame(data)

print(df)
print(df['Nome'])
print(df['Altura'])

print('\nIDADE: \nVariável Quantitativa Discreta')
print(df['Idade'])

print('\nALTURA: \nVariável Quantitativa Continua')
print(df['Altura'])

print('\nNOME: \nVariável Qualitativa Nominal')
print(df['Nome'])

print('\nGÊNERO: \nVariável Qualitativa Nominal')
print(df['Gênero'])