"""
automation_script.py
Q1 follow-up batch pipeline: combines Jan2.csv, Feb2.csv and Mar2.csv,
cleans the data, builds six charts and exports verification_combined.csv
plus verification_report.html (charts embedded, always visible).

Run from Jupyter Notebook with:
    %run automation_script.py
The script locates the Q1_Followup folder automatically, so it works no
matter whether the working directory is Scripts, Q1_Followup or the
project folder itself.
"""

import os
import sys
import glob
import base64

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------------
# Styling
# ----------------------------------------------------------------------------
try:
    matplotlib.style.use('seaborn-v0_8-darkgrid')
except Exception:
    matplotlib.style.use('ggplot')

plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

Q1_FILES = ['Jan2.csv', 'Feb2.csv', 'Mar2.csv']
NUMERIC_COLS = ['Impressions', 'Clicks', 'Spend', 'Conversions']
DEFAULT_LIMITS = {'Social': 50000, 'Search': 60000, 'Email': 30000, 'Display': 40000}
PALETTE = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#3B7A57', '#6A4C93']


# ----------------------------------------------------------------------------
# Path discovery
# ----------------------------------------------------------------------------
def script_directory():
    try:
        return os.path.dirname(os.path.abspath(__file__))
    except NameError:                      # executed inside an interactive kernel
        return os.getcwd()


def search_directories():
    here = script_directory()
    parent = os.path.dirname(here)
    raw = [
        os.getcwd(),
        os.path.join(os.getcwd(), 'Q1_Followup'),
        here,
        os.path.join(here, 'Q1_Followup'),
        parent,
        os.path.join(parent, 'Q1_Followup'),
        os.path.join(os.path.expanduser('~'), 'Documents',
                     'Marketing_Campaign_Analysis', 'Q1_Followup'),
    ]
    seen, ordered = set(), []
    for path in raw:
        path = os.path.normpath(path)
        if path not in seen and os.path.isdir(path):
            seen.add(path)
            ordered.append(path)
    return ordered


def pretty_path(path):
    """Return a short, readable path relative to the user's Documents folder."""
    try:
        docs = os.path.join(os.path.expanduser('~'), 'Documents')
        if path.startswith(docs):
            rel = os.path.relpath(path, docs)
            return os.path.join('Documents', rel)
    except Exception:
        pass
    return path


def locate_inputs():
    """Return (input_directory, output_directory, {name: full_path})."""
    for folder in search_directories():
        found = {name: os.path.join(folder, name)
                 for name in Q1_FILES
                 if os.path.isfile(os.path.join(folder, name))}
        if found:
            if os.path.basename(folder).lower() == 'q1_followup':
                out_dir = os.path.dirname(folder)
            else:
                out_dir = folder
            return folder, out_dir, found

    for root in search_directories():
        for candidate in glob.glob(os.path.join(root, '**', 'Q1_Followup'), recursive=True):
            found = {name: os.path.join(candidate, name)
                     for name in Q1_FILES
                     if os.path.isfile(os.path.join(candidate, name))}
            if found:
                return candidate, os.path.dirname(candidate), found

    raise FileNotFoundError(
        "Q1 input files not found. Expected Jan2.csv, Feb2.csv and Mar2.csv "
        "inside the Q1_Followup folder."
    )


INPUT_DIR, OUTPUT_DIR, INPUT_PATHS = locate_inputs()
CHARTS_DIR = os.path.join(OUTPUT_DIR, 'Charts')
os.makedirs(CHARTS_DIR, exist_ok=True)

print("Input folder  :", pretty_path(INPUT_DIR))
print("Output folder :", pretty_path(OUTPUT_DIR))
print("Files found   :", ", ".join(sorted(INPUT_PATHS)))


# ----------------------------------------------------------------------------
# Combine and clean
# ----------------------------------------------------------------------------
frames = []
for name in Q1_FILES:                                   # keep Jan -> Feb -> Mar order
    if name in INPUT_PATHS:
        frame = pd.read_csv(INPUT_PATHS[name])
        frame['Source_File'] = name
        frames.append(frame)
        print(f"  {name}: {len(frame)} rows")
    else:
        print(f"  {name}: MISSING - skipped")

if not frames:
    raise ValueError("No Q1 CSV files could be read - nothing to concatenate.")

combined = pd.concat(frames, ignore_index=True)
rows_before = len(combined)

combined = combined.drop_duplicates(subset=[c for c in combined.columns if c != 'Source_File'])
combined['Date'] = pd.to_datetime(combined['Date'], errors='coerce')
for col in NUMERIC_COLS:
    combined[col] = pd.to_numeric(combined[col], errors='coerce')
    median_value = combined[col].median()
    combined[col] = combined[col].fillna(0 if pd.isna(median_value) else median_value)

combined = combined.drop(columns=['Source_File'])
combined = combined.sort_values('Date').reset_index(drop=True)

verification_csv = os.path.join(OUTPUT_DIR, 'verification_combined.csv')
combined.to_csv(verification_csv, index=False)
print(f"\nDuplicates removed: {rows_before - len(combined)}")
print(f"✓ verification_combined.csv  ({len(combined)} records)")


# ----------------------------------------------------------------------------
# Budget limits (reference workbook if reachable, otherwise defaults)
# ----------------------------------------------------------------------------
def load_budget_limits():
    for folder in [OUTPUT_DIR, os.path.join(OUTPUT_DIR, 'Reference_Data'),
                   os.path.join(os.path.dirname(OUTPUT_DIR), 'Reference_Data')]:
        caps_path = os.path.join(folder, 'channel_caps.xlsx')
        if os.path.isfile(caps_path):
            try:
                caps = pd.read_excel(caps_path)
                caps.columns = [str(c).strip() for c in caps.columns]
                if {'Channel', 'Annual_Budget_Limit'}.issubset(caps.columns):
                    limits = dict(zip(caps['Channel'].astype(str),
                                      pd.to_numeric(caps['Annual_Budget_Limit'],
                                                    errors='coerce')))
                    limits = {k: float(v) for k, v in limits.items() if pd.notna(v)}
                    if limits:
                        print("Budget limits loaded from channel_caps.xlsx")
                        return limits
            except Exception as exc:
                print(f"channel_caps.xlsx could not be read ({exc}); using defaults")
    print("Budget limits: built-in defaults")
    return dict(DEFAULT_LIMITS)


CHANNEL_LIMITS = load_budget_limits()


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def img_to_base64(filepath):
    with open(filepath, 'rb') as handle:
        return base64.b64encode(handle.read()).decode('utf-8')


def save_chart(filename):
    path = os.path.join(CHARTS_DIR, filename)
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"✓ Charts/{filename}")
    return img_to_base64(path)


def label_bars(ax, bars, template, offset_ratio=0.01, fontsize=9):
    heights = [bar.get_height() for bar in bars]
    top = max(heights) if heights else 0
    offset = (top * offset_ratio) or 0.5
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2.0, height + offset,
                template.format(height), ha='center', va='bottom',
                fontweight='bold', fontsize=fontsize)


def conversion_table(data):
    grouped = data.groupby('Campaign')[['Clicks', 'Conversions']].sum()
    rate = (grouped['Conversions'] / grouped['Clicks'].replace(0, pd.NA)) * 100
    return rate.fillna(0).astype(float).sort_values(ascending=False)


# ----------------------------------------------------------------------------
# 1. Channel spend
# ----------------------------------------------------------------------------
spend_per_channel = combined.groupby('Channel')['Spend'].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(spend_per_channel.index, spend_per_channel.values,
              color=[PALETTE[i % len(PALETTE)] for i in range(len(spend_per_channel))],
              edgecolor='black', linewidth=0.5)
ax.set_title('Q1 Total Marketing Spend by Channel', fontweight='bold', pad=18)
ax.set_xlabel('Marketing Channel', fontweight='bold')
ax.set_ylabel('Total Spend ($)', fontweight='bold')
ax.grid(axis='y', alpha=0.3, linestyle='--')
ax.set_ylim(0, (spend_per_channel.max() or 1) * 1.15)
label_bars(ax, bars, '${:,.0f}')
img1_b64 = save_chart('q1_channel_spend.png')

# ----------------------------------------------------------------------------
# 2. Campaign conversion rates
# ----------------------------------------------------------------------------
conv_rate = conversion_table(combined)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(conv_rate.index, conv_rate.values, color='#2E86AB',
              edgecolor='black', linewidth=0.5)
ax.set_title('Q1 Campaign Conversion Rates', fontweight='bold', pad=18)
ax.set_xlabel('Campaign', fontweight='bold')
ax.set_ylabel('Conversion Rate (%)', fontweight='bold')
ax.grid(axis='y', alpha=0.3, linestyle='--')
ax.set_ylim(0, (conv_rate.max() or 1) * 1.18)
label_bars(ax, bars, '{:.1f}%')
img2_b64 = save_chart('q1_campaign_conversion_rates.png')

# ----------------------------------------------------------------------------
# 3. Monthly spend trend
# ----------------------------------------------------------------------------
monthly_spend = (combined.assign(Month=combined['Date'].dt.to_period('M'))
                 .groupby('Month')['Spend'].sum().sort_index())
month_labels = [str(p) for p in monthly_spend.index]
fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(month_labels, monthly_spend.values, marker='o', linewidth=2.5,
        markersize=9, color='#2E86AB', markeredgecolor='black', markeredgewidth=0.5)
ax.fill_between(month_labels, monthly_spend.values, alpha=0.2, color='#2E86AB')
for x, y in zip(month_labels, monthly_spend.values):
    ax.annotate(f'${y:,.0f}', (x, y), textcoords='offset points',
                xytext=(0, 10), ha='center', fontweight='bold', fontsize=9)
ax.set_title('Q1 Monthly Marketing Spend Trends', fontweight='bold', pad=18)
ax.set_xlabel('Month', fontweight='bold')
ax.set_ylabel('Total Spend ($)', fontweight='bold')
ax.grid(alpha=0.3, linestyle='--')
ax.set_ylim(0, (monthly_spend.max() or 1) * 1.2)
img3_b64 = save_chart('q1_monthly_spend_trends.png')

# ----------------------------------------------------------------------------
# 4. Channel click share
# ----------------------------------------------------------------------------
click_share = combined.groupby('Channel')['Clicks'].sum()
click_share = click_share[click_share > 0]
fig, ax = plt.subplots(figsize=(9, 8))
if click_share.empty:
    ax.text(0.5, 0.5, 'No click data available', ha='center', va='center')
    ax.set_axis_off()
else:
    wedges, texts, autotexts = ax.pie(
        click_share.values, labels=click_share.index, autopct='%1.1f%%',
        colors=[PALETTE[i % len(PALETTE)] for i in range(len(click_share))],
        startangle=90, pctdistance=0.78,
        wedgeprops=dict(edgecolor='black', linewidth=0.5))
    for text in texts:
        text.set_fontweight('bold')
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(11)
ax.set_title('Q1 Channel Click Share Distribution', fontweight='bold', pad=18)
img4_b64 = save_chart('q1_channel_click_share.png')

# ----------------------------------------------------------------------------
# 5. Impressions vs conversions
# ----------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 7))
scatter = ax.scatter(combined['Impressions'], combined['Conversions'],
                     c=combined['Spend'], cmap='viridis', alpha=0.65,
                     edgecolors='black', linewidth=0.4, s=45)
ax.set_title('Q1 Impressions vs Conversions (Colour = Spend)', fontweight='bold', pad=18)
ax.set_xlabel('Impressions', fontweight='bold')
ax.set_ylabel('Conversions', fontweight='bold')
ax.grid(alpha=0.3, linestyle='--')
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Spend ($)', fontweight='bold')
img5_b64 = save_chart('q1_impressions_vs_conversions.png')

# ----------------------------------------------------------------------------
# 6. Budget utilisation
# ----------------------------------------------------------------------------
channels = list(CHANNEL_LIMITS.keys())
for channel in spend_per_channel.index:
    if channel not in channels:
        channels.append(channel)

actual = [float(spend_per_channel.get(ch, 0)) for ch in channels]
limits = [float(CHANNEL_LIMITS.get(ch, 0)) for ch in channels]
utilization = [(a / l * 100) if l else 0 for a, l in zip(actual, limits)]

fig, ax = plt.subplots(figsize=(12, 7))
positions = range(len(channels))
width = 0.35
bars_actual = ax.bar([p - width / 2 for p in positions], actual, width,
                     label='Actual Q1 Spend', color='#2E86AB',
                     edgecolor='black', linewidth=0.5)
bars_limit = ax.bar([p + width / 2 for p in positions], limits, width,
                    label='Annual Budget Limit', color='#C73E1D',
                    edgecolor='black', linewidth=0.5, alpha=0.75)
ax.set_title('Q1 Budget Utilization by Channel', fontweight='bold', pad=18)
ax.set_xlabel('Channel', fontweight='bold')
ax.set_ylabel('Amount ($)', fontweight='bold')
ax.set_xticks(list(positions))
ax.set_xticklabels(channels)
ax.legend(loc='upper right', frameon=True, shadow=True)
ax.grid(axis='y', alpha=0.3, linestyle='--')
top = max(actual + limits) or 1
ax.set_ylim(0, top * 1.25)
label_bars(ax, bars_actual, '${:,.0f}', offset_ratio=0.012, fontsize=8)
label_bars(ax, bars_limit, '${:,.0f}', offset_ratio=0.012, fontsize=8)
for pos, a, l, util in zip(positions, actual, limits, utilization):
    ax.text(pos, max(a, l) + top * 0.09, f'{util:.1f}%', ha='center',
            va='bottom', fontweight='bold', fontsize=10, color='#A23B72')
img6_b64 = save_chart('q1_budget_utilization.png')


# ----------------------------------------------------------------------------
# Summary values
# ----------------------------------------------------------------------------
total_records = len(combined)
total_spend = float(combined['Spend'].sum())
total_clicks = float(combined['Clicks'].sum())
total_impressions = float(combined['Impressions'].sum())
total_conversions = float(combined['Conversions'].sum())
avg_ctr = (total_clicks / total_impressions * 100) if total_impressions else 0
avg_conv_rate = (total_conversions / total_clicks * 100) if total_clicks else 0

channel_rows = "\n".join(
    f"<tr><td>{ch}</td><td>${spend_per_channel.get(ch, 0):,.2f}</td>"
    f"<td>${CHANNEL_LIMITS.get(ch, 0):,.2f}</td>"
    f"<td>{((spend_per_channel.get(ch, 0) / CHANNEL_LIMITS[ch] * 100) if CHANNEL_LIMITS.get(ch) else 0):.1f}%</td></tr>"
    for ch in channels
)


# ----------------------------------------------------------------------------
# HTML report (charts embedded as base64 so they always render)
# ----------------------------------------------------------------------------
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Q1 Marketing Campaign Data Analysis</title>
<style>
    body {{
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        max-width: 1200px; margin: 0 auto; padding: 20px;
        background-color: #f5f5f5; color: #222;
    }}
    .header {{
        background: linear-gradient(135deg, #2E86AB 0%, #A23B72 100%);
        color: #fff; padding: 30px; border-radius: 10px; margin-bottom: 28px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.12);
    }}
    .header h1 {{ margin: 0; font-size: 2.3em; }}
    .summary-box, .chart-section {{
        background: #fff; padding: 24px; border-radius: 8px;
        margin-bottom: 24px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }}
    .summary-box h2, .chart-section h2 {{
        color: #2E86AB; border-bottom: 3px solid #2E86AB;
        padding-bottom: 10px; margin-top: 0;
    }}
    .summary-grid {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 16px;
        margin-top: 18px;
    }}
    .metric-card {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff; padding: 18px 14px; border-radius: 8px; text-align: center;
        box-shadow: 0 2px 6px rgba(102, 126, 234, 0.25);
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        min-height: 110px;
    }}
    .metric-value {{
        font-size: 1.55em;
        font-weight: bold;
        margin: 6px 0 4px;
        line-height: 1.1;
        white-space: nowrap;
    }}
    .metric-label {{
        font-size: 0.85em;
        opacity: 0.95;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    .chart-section img {{
        max-width: 100%; height: auto; display: block; margin: 18px auto 0;
        border-radius: 5px; box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 14px; }}
    th, td {{ border: 1px solid #dcdcdc; padding: 10px; text-align: right; }}
    th {{ background: #2E86AB; color: #fff; }}
    td:first-child, th:first-child {{ text-align: left; }}
    tbody tr:nth-child(even) {{ background: #f2f6f9; }}
    .footer {{ text-align: center; padding: 18px; color: #666; font-size: 0.9em; }}
    @media (max-width: 768px) {{
        .summary-grid {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media (max-width: 480px) {{
        .summary-grid {{ grid-template-columns: 1fr; }}
    }}
</style>
</head>
<body>
    <div class="header">
        <h1>Q1 Marketing Campaign Data Analysis</h1>
    </div>

    <div class="summary-box">
        <h2>Executive Summary</h2>
        <div class="summary-grid">
            <div class="metric-card">
                <div class="metric-label">Total Records</div>
                <div class="metric-value">{total_records:,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Spend</div>
                <div class="metric-value">${total_spend:,.0f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Clicks</div>
                <div class="metric-value">{total_clicks:,.0f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Conversions</div>
                <div class="metric-value">{total_conversions:,.0f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Click-Through Rate</div>
                <div class="metric-value">{avg_ctr:.2f}%</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Conversion Rate</div>
                <div class="metric-value">{avg_conv_rate:.1f}%</div>
            </div>
        </div>
    </div>

    <div class="summary-box">
        <h2>Q1 Channel Totals</h2>
        <table>
            <thead>
                <tr><th>Channel</th><th>Q1 Spend</th><th>Annual Budget Limit</th><th>Utilization</th></tr>
            </thead>
            <tbody>
                {channel_rows}
            </tbody>
        </table>
    </div>

    <div class="chart-section">
        <h2>1. Channel Spend Analysis</h2>
        <p>Total Q1 marketing spend distributed across the channels.</p>
        <img src="data:image/png;base64,{img1_b64}" alt="Q1 Channel Spend">
    </div>

    <div class="chart-section">
        <h2>2. Campaign Conversion Rates</h2>
        <p>Conversions divided by clicks for every campaign in the Q1 follow-up batch.</p>
        <img src="data:image/png;base64,{img2_b64}" alt="Q1 Campaign Conversion Rates">
    </div>

    <div class="chart-section">
        <h2>3. Monthly Spend Trends</h2>
        <p>Spend movement across the three Q1 follow-up months.</p>
        <img src="data:image/png;base64,{img3_b64}" alt="Q1 Monthly Spend Trends">
    </div>

    <div class="chart-section">
        <h2>4. Channel Click Share</h2>
        <p>Share of total Q1 clicks contributed by each channel.</p>
        <img src="data:image/png;base64,{img4_b64}" alt="Q1 Channel Click Share">
    </div>

    <div class="chart-section">
        <h2>5. Impressions vs Conversions</h2>
        <p>Relationship between impressions and conversions, coloured by spend.</p>
        <img src="data:image/png;base64,{img5_b64}" alt="Q1 Impressions vs Conversions">
    </div>

    <div class="chart-section">
        <h2>6. Budget Utilization</h2>
        <p>Actual Q1 spend compared with the annual budget limit of each channel.</p>
        <img src="data:image/png;base64,{img6_b64}" alt="Q1 Budget Utilization">
    </div>

    <div class="footer">
        <p>Q1 Marketing Campaign Data Analysis</p>
    </div>
</body>
</html>
"""

report_path = os.path.join(OUTPUT_DIR, 'verification_report.html')
with open(report_path, 'w', encoding='utf-8') as handle:
    handle.write(html_content)

print("✓ verification_report.html")
print("\n" + "=" * 62)
print(f"Records: {total_records:,} | Spend: ${total_spend:,.2f} | "
      f"Clicks: {total_clicks:,.0f} | Conversions: {total_conversions:,.0f}")
print("Q1 batch pipeline completed successfully.")
print("=" * 62)