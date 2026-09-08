import pandas as pd
import matplotlib.pyplot as plt

# Create the financial dataset
data = {
    'Company': ['Nvidia', 'Nvidia', 'Nvidia', 'Nvidia', 'Nvidia',
                'JP Morgan', 'JP Morgan', 'JP Morgan', 'JP Morgan', 'JP Morgan',
                'Netflix', 'Netflix', 'Netflix', 'Netflix', 'Netflix',
                'Meta', 'Meta', 'Meta', 'Meta', 'Meta',
                'Amazon', 'Amazon', 'Amazon', 'Amazon', 'Amazon'],
    'Year': [2020, 2021, 2022, 2023, 2024] * 5,
    'Revenue': [10918, 16675, 26914, 60922, 130497,
                119543, 127202, 128695, 154794, 170861,
                24996, 29698, 31616, 33723, 38644,
                85965, 117929, 116609, 134902, 164501,
                386064, 469822, 513983, 574785, 637959],
    'Net_Income': [4332, 9752, 4368, 29760, 72880,
                   29131, 48334, 37676, 49552, 58476,
                   2761, 5116, 4492, 5408, 7367,
                   29146, 39370, 23200, 39098, 50735,
                   21331, 33364, -2722, 30425, 59248],
    'Profit_Margin': [39.7, 58.5, 16.2, 48.9, 55.9,
                      24.4, 38.0, 29.3, 32.0, 34.2,
                      11.0, 17.2, 14.2, 16.0, 19.1,
                      33.9, 33.4, 19.9, 29.0, 30.8,
                      5.5, 7.1, -0.5, 5.3, 9.3]
}

# Load into a pandas DataFrame
df = pd.DataFrame(data)
print(df)

# Basic summary statistics
print("\n--- Summary Statistics ---")
print(df.describe())

# Average profit margin by company
print("\n--- Average Profit Margin by Company ---")
avg_margin = df.groupby('Company')['Profit_Margin'].mean().round(2)
print(avg_margin.sort_values(ascending=False))

# Total revenue by company
print("\n--- Total Revenue by Company ---")
total_revenue = df.groupby('Company')['Revenue'].sum()
print(total_revenue.sort_values(ascending=False))

# Chart 1 — Revenue over time for all companies
fig, ax = plt.subplots(figsize=(10, 6))

for company in df['Company'].unique():
    company_data = df[df['Company'] == company]
    ax.plot(company_data['Year'], company_data['Revenue'], marker='o', label=company)

ax.set_title('Revenue Growth 2020-2024 by Company')
ax.set_xlabel('Year')
ax.set_ylabel('Revenue (Millions USD)')
ax.legend()
plt.tight_layout()
plt.savefig('/Users/rajeeveaga/Desktop/revenue_chart.png')
plt.show()
print("Revenue chart saved!")

# Chart 2 — Average profit margin by company
fig, ax = plt.subplots(figsize=(10, 6))

avg_margin = df.groupby('Company')['Profit_Margin'].mean().round(2)
avg_margin_sorted = avg_margin.sort_values(ascending=False)

ax.bar(avg_margin_sorted.index, avg_margin_sorted.values, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'])
ax.set_title('Average Profit Margin by Company (2020-2024)')
ax.set_xlabel('Company')
ax.set_ylabel('Average Profit Margin (%)')
plt.tight_layout()
plt.savefig('/Users/rajeeveaga/Desktop/profit_margin_chart.png')
plt.show()
print("Profit margin chart saved!")