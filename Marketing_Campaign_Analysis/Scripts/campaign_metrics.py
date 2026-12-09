import pandas as pd

df = pd.read_csv("combined_cleaned.csv")

# Total spend per channel
spend_per_channel = df.groupby('Channel')['Spend'].sum().reset_index()

# Click-through rate (CTR)
df['CTR'] = df['Clicks'] / df['Impressions']

# Conversion rate per campaign
conv_rate_per_campaign = df.groupby('Campaign').apply(
    lambda x: x['Conversions'].sum() / x['Clicks'].sum() if x['Clicks'].sum() > 0 else 0
).reset_index(name='Conversion_Rate')

# Monthly spend trends
df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M').astype(str)
monthly_spend = df.groupby('Month')['Spend'].sum().reset_index()

# Export as CSV
spend_per_channel.to_csv("campaign_summary_metrics.csv", index=False)
print("campaign_summary_metrics.csv exported successfully.")
