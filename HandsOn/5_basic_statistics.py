import pandas as pd

df = pd.read_csv('sales.csv')
print('Average Sale:', df['Total_Sale'].mean())
print('Highest Sale:', df['Total_Sale'].max())
print('Lowest Sale:', df['Total_Sale'].min())