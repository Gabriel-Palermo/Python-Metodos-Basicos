import pandas as pd
df = pd.read_csv('vendas.csv', sep= ',', header=0)
df.head(2)

print(df.head())