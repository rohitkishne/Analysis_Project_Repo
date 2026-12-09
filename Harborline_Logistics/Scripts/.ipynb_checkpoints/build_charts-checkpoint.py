import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("cleaned_sales.csv")

# Region sales plot
region_sales = df.groupby('region')['order_revenue'].sum().reset_index()
plt.figure(figsize=(8, 6))
plt.bar(region_sales['region'], region_sales['order_revenue'])
plt.title('Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue')
plt.savefig("region_sales_plot.png")
plt.close()

# Monthly trend plot
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.to_period('M')
monthly_sales = df.groupby('month')['order_revenue'].sum().reset_index()
monthly_sales['month'] = monthly_sales['month'].astype(str)

plt.figure(figsize=(10, 6))
plt.plot(monthly_sales['month'], monthly_sales['order_revenue'], marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_trend_plot.png")
plt.close()

print("build_charts.py executed successfully.")