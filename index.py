import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('your_dataset.csv')


df.columns = df.columns.str.strip().str.title()


df.dropna(subset=['Date', 'Sales', 'Profit'], inplace=True)

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df.dropna(subset=['Date'], inplace=True)


plt.figure(figsize=(8,5))
plt.bar(df['Category'], df['Sales'], color='skyblue')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.savefig('bar_chart.png')
plt.show()


df.sort_values('Date', inplace=True)
plt.plot(df['Date'], df['Profit'], color='green')
plt.title('Profit Over Time')
plt.xlabel('Date')
plt.ylabel('Profit')
plt.savefig('line_chart.png')
plt.show()


plt.scatter(df['Sales'], df['Profit'], color='red')
plt.title('Sales vs Profit')
plt.xlabel('Sales')
plt.ylabel('Profit')
plt.savefig('scatter_plot.png')
plt.show()