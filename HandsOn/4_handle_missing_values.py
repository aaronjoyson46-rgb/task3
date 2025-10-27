import pandas as pd

df = pd.read_csv('sales.csv')
df.fillna(0, inplace=True)
print(df.head())