import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data and caps
shipments = pd.read_csv('cleaned_shipments.csv')
caps = pd.read_excel('Source_Data/carrier_sla_caps.xlsx')

# Merge to get Max_Hours and SLA_Penalty
merged = shipments.merge(caps, on='carrier', how='left')
merged['is_breach'] = merged['delivery_hours'] > merged['Max_Hours']

# Calculate breaches and penalties
breach_counts = merged[merged['is_breach']].groupby('carrier').size().reset_index(name='breach_count')
breach_counts['total_penalty'] = breach_counts['breach_count'] * breach_counts['carrier'].map(caps.set_index('carrier')['SLA_Penalty'])

# Calculate net freight cost
net_freight = merged.groupby('carrier')['net_cost'].sum().reset_index(name='net_freight_cost')

# Combine summary
summary = breach_counts.merge(net_freight, on='carrier', how='outer').fillna(0)

# Create 800x600 matplotlib bar chart
plt.figure(figsize=(8, 6)) 
plt.bar(summary['carrier'], summary['net_freight_cost'], label='Net Freight Cost')
plt.bar(summary['carrier'], summary['total_penalty'], label='Total SLA Penalty', alpha=0.7)
plt.title('Q3 Carrier SLA Breaches and Penalties',fontweight='bold')
plt.xlabel('Carrier', fontweight='bold')
plt.ylabel('Amount',fontweight='bold')
plt.legend()
plt.savefig('carrier_sla_chart.png', dpi=100)