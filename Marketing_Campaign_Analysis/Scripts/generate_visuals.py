import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os
import base64

# Set professional style
matplotlib.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

# Create Charts directory in current working directory
os.makedirs("Charts", exist_ok=True)

# Read data from current directory
df = pd.read_csv("combined_cleaned.csv")
df['Date'] = pd.to_datetime(df['Date'])

print(f"Loaded {len(df)} records from combined_cleaned.csv")

# Helper function to convert image to base64 for HTML embedding
def img_to_base64(filepath):
    with open(filepath, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

# 1. Channel Spend Analysis
fig, ax = plt.subplots(figsize=(10, 6))
spend_per_channel = df.groupby('Channel')['Spend'].sum().sort_values(ascending=False)
colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
bars = ax.bar(spend_per_channel.index, spend_per_channel.values, color=colors, edgecolor='black', linewidth=0.5)
ax.set_title('Total Marketing Spend by Channel', fontweight='bold', pad=20)
ax.set_xlabel('Marketing Channel', fontweight='bold')
ax.set_ylabel('Total Spend ($)', fontweight='bold')
ax.grid(axis='y', alpha=0.3, linestyle='--')
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'${height:,.0f}',
            ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig("Charts/channel_spend.png", dpi=300, bbox_inches='tight')
plt.close()
img1_b64 = img_to_base64("Charts/channel_spend.png")
print("✓ Generated Charts/channel_spend.png")

# 2. Campaign Conversion Rates
fig, ax = plt.subplots(figsize=(10, 6))
conv_rate = df.groupby('Campaign').apply(
    lambda x: (x['Conversions'].sum() / x['Clicks'].sum() * 100) if x['Clicks'].sum() > 0 else 0
).reset_index(name='Conversion_Rate')
conv_rate = conv_rate.sort_values('Conversion_Rate', ascending=False)
bars = ax.bar(conv_rate['Campaign'], conv_rate['Conversion_Rate'], 
              color='#2E86AB', edgecolor='black', linewidth=0.5)
ax.set_title('Campaign Conversion Rates', fontweight='bold', pad=20)
ax.set_xlabel('Campaign', fontweight='bold')
ax.set_ylabel('Conversion Rate (%)', fontweight='bold')
ax.grid(axis='y', alpha=0.3, linestyle='--')
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{height:.1f}%',
            ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig("Charts/campaign_conversion_rates.png", dpi=300, bbox_inches='tight')
plt.close()
img2_b64 = img_to_base64("Charts/campaign_conversion_rates.png")
print("✓ Generated Charts/campaign_conversion_rates.png")

# 3. Monthly Spend Trends
fig, ax = plt.subplots(figsize=(12, 6))
df['Month'] = df['Date'].dt.to_period('M')
monthly_spend = df.groupby('Month')['Spend'].sum()
monthly_spend.index = monthly_spend.index.astype(str)
ax.plot(monthly_spend.index, monthly_spend.values, marker='o', linewidth=2.5, 
        markersize=8, color='#2E86AB', markeredgecolor='black', markeredgewidth=0.5)
ax.fill_between(monthly_spend.index, monthly_spend.values, alpha=0.2, color='#2E86AB')
ax.set_title('Monthly Marketing Spend Trends', fontweight='bold', pad=20)
ax.set_xlabel('Month', fontweight='bold')
ax.set_ylabel('Total Spend ($)', fontweight='bold')
ax.grid(alpha=0.3, linestyle='--')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("Charts/monthly_spend_trends.png", dpi=300, bbox_inches='tight')
plt.close()
img3_b64 = img_to_base64("Charts/monthly_spend_trends.png")
print("✓ Generated Charts/monthly_spend_trends.png")

# 4. Channel Click Share
fig, ax = plt.subplots(figsize=(10, 8))
click_share = df.groupby('Channel')['Clicks'].sum()
colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
wedges, texts, autotexts = ax.pie(click_share.values, labels=click_share.index, 
                                    autopct='%1.1f%%', colors=colors, 
                                    startangle=90, pctdistance=0.85,
                                    wedgeprops=dict(edgecolor='black', linewidth=0.5))
for text in texts:
    text.set_fontweight('bold')
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(11)
ax.set_title('Channel Click Share Distribution', fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig("Charts/channel_click_share.png", dpi=300, bbox_inches='tight')
plt.close()
img4_b64 = img_to_base64("Charts/channel_click_share.png")
print("✓ Generated Charts/channel_click_share.png")

# 5. Impressions vs Conversions
fig, ax = plt.subplots(figsize=(10, 7))
scatter = ax.scatter(df['Impressions'], df['Conversions'], 
                     c=df['Spend'], cmap='viridis', alpha=0.6, 
                     edgecolors='black', linewidth=0.5, s=50)
ax.set_title('Impressions vs Conversions (Color = Spend)', fontweight='bold', pad=20)
ax.set_xlabel('Impressions', fontweight='bold')
ax.set_ylabel('Conversions', fontweight='bold')
ax.grid(alpha=0.3, linestyle='--')
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Spend ($)', fontweight='bold')
plt.tight_layout()
plt.savefig("Charts/impressions_vs_conversions.png", dpi=300, bbox_inches='tight')
plt.close()
img5_b64 = img_to_base64("Charts/impressions_vs_conversions.png")
print("✓ Generated Charts/impressions_vs_conversions.png")

# 6. Budget Utilization
fig, ax = plt.subplots(figsize=(12, 7))
channel_actual = df.groupby('Channel')['Spend'].sum()
channel_limits = {'Social': 50000, 'Search': 60000, 'Email': 30000, 'Display': 40000}
channels = list(channel_limits.keys())
actual = [channel_actual.get(ch, 0) for ch in channels]
limits = [channel_limits[ch] for ch in channels]
utilization = [(a/l)*100 for a, l in zip(actual, limits)]

x = range(len(channels))
width = 0.35
bars1 = ax.bar([i - width/2 for i in x], actual, width, label='Actual Spend', 
               color='#2E86AB', edgecolor='black', linewidth=0.5)
bars2 = ax.bar([i + width/2 for i in x], limits, width, label='Budget Limit', 
               color='#C73E1D', edgecolor='black', linewidth=0.5, alpha=0.7)

ax.set_title('Budget Utilization by Channel', fontweight='bold', pad=20)
ax.set_xlabel('Channel', fontweight='bold')
ax.set_ylabel('Amount ($)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(channels)
ax.legend(loc='upper right', frameon=True, shadow=True)
ax.grid(axis='y', alpha=0.3, linestyle='--')

for i, (bar1, bar2, util) in enumerate(zip(bars1, bars2, utilization)):
    ax.text(bar1.get_x(), bar1.get_height() + 500, 
            f'${bar1.get_height():,.0f}', 
            ha='center', va='bottom', fontweight='bold', fontsize=9)
    ax.text(bar2.get_x(), bar2.get_height() + 500, 
            f'${bar2.get_height():,.0f}', 
            ha='center', va='bottom', fontweight='bold', fontsize=9)
    ax.text(i, max(bar1.get_height(), bar2.get_height()) + 2000, 
            f'{util:.1f}%', 
            ha='center', va='bottom', fontweight='bold', fontsize=10, color='#A23B72')

plt.tight_layout()
plt.savefig("Charts/budget_utilization.png", dpi=300, bbox_inches='tight')
plt.close()
img6_b64 = img_to_base64("Charts/budget_utilization.png")
print("✓ Generated Charts/budget_utilization.png")

# Generate comprehensive HTML report with embedded base64 images
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Marketing Campaign Data Analysis</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #2E86AB 0%, #A23B72 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
        }}
        .summary-box {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .metric-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .metric-value {{
            font-size: 2em;
            font-weight: bold;
            margin: 10px 0;
        }}
        .metric-label {{
            font-size: 0.9em;
            opacity: 0.9;
        }}
        .chart-section {{
            background: white;
            padding: 25px;
            border-radius: 8px;
            margin-bottom: 25px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .chart-section h2 {{
            color: #2E86AB;
            border-bottom: 3px solid #2E86AB;
            padding-bottom: 10px;
            margin-top: 0;
        }}
        .chart-section img {{
            max-width: 100%;
            height: auto;
            display: block;
            margin: 20px auto;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.15);
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📊 Marketing Campaign Data Analysis</h1>
    </div>

    <div class="summary-box">
        <h2>📈 Executive Summary</h2>
        <div class="summary-grid">
            <div class="metric-card">
                <div class="metric-label">Total Records</div>
                <div class="metric-value">{len(df):,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Spend</div>
                <div class="metric-value">${df['Spend'].sum():,.0f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Conversions</div>
                <div class="metric-value">{df['Conversions'].sum():,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Avg Conversion Rate</div>
                <div class="metric-value">{(df['Conversions'].sum() / df['Clicks'].sum() * 100):.1f}%</div>
            </div>
        </div>
    </div>

    <div class="chart-section">
        <h2>1. Channel Spend Analysis</h2>
        <p>This visualization shows the total marketing spend distributed across different channels, helping identify which channels receive the most investment.</p>
        <img src="data:image/png;base64,{img1_b64}" alt="Channel Spend">
    </div>

    <div class="chart-section">
        <h2>2. Campaign Conversion Rates</h2>
        <p>Conversion rates by campaign, indicating the effectiveness of each campaign in turning clicks into conversions.</p>
        <img src="data:image/png;base64,{img2_b64}" alt="Campaign Conversion Rates">
    </div>

    <div class="chart-section">
        <h2>3. Monthly Spend Trends</h2>
        <p>Tracking marketing spend over time to identify seasonal patterns and budget allocation trends.</p>
        <img src="data:image/png;base64,{img3_b64}" alt="Monthly Spend Trends">
    </div>

    <div class="chart-section">
        <h2>4. Channel Click Share</h2>
        <p>Distribution of total clicks across channels, showing which channels drive the most traffic.</p>
        <img src="data:image/png;base64,{img4_b64}" alt="Channel Click Share">
    </div>

    <div class="chart-section">
        <h2>5. Impressions vs Conversions</h2>
        <p>Scatter plot showing the relationship between impressions and conversions, with spend indicated by color intensity.</p>
        <img src="data:image/png;base64,{img5_b64}" alt="Impressions vs Conversions">
    </div>

    <div class="chart-section">
        <h2>6. Budget Utilization</h2>
        <p>Comparison of actual spend versus budget limits for each channel, with utilization percentages to assess budget efficiency.</p>
        <img src="data:image/png;base64,{img6_b64}" alt="Budget Utilization">
    </div>

    <div class="footer">
        <p>Marketing Campaign Data Analysis</p>
    </div>
</body>
</html>
"""

with open("summary_report.html", "w", encoding='utf-8') as f:
    f.write(html_content)

print("✓ Generated summary_report.html")
print("\n" + "="*60)
print("All visualizations and reports generated successfully!")
print("="*60)