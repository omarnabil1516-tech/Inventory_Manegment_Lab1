# --- Corrected and Final Code ---

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create the DataFrame from the provided data
data = {
    'Item ID': ['A', 'D', 'B', 'P', 'O', 'G', 'J', 'R', 'E', 'N', 'H', 'T', 'I', 'M', 'F', 'C', 'K', 'Q', 'L', 'S'],
    'Di (units/year)': [80, 2442, 514, 715, 101, 1541, 2232, 35, 6289, 12, 4, 4, 25, 6, 128, 19, 2, 1, 1, 1],
    'vi ($/unit)': [422.33, 16.11, 54.07, 20.78, 59.50, 2.96, 2.48, 19.52, 4.61, 25.89, 22.05, 29.86, 5.01, 9.01, 0.63, 0.65, 4.78, 2.93, 38.03, 28.88]
}

df = pd.DataFrame(data)

# Step 2: Perform the DBV Calculations
# Calculate dollar usage
df['wi ($)'] = df['Di (units/year)'] * df['vi ($/unit)']

# Sort by dollar usage in descending order
df_sorted = df.sort_values(by='wi ($)', ascending=False).reset_index(drop=True)

# Calculate total dollar usage (THIS IS THE CORRECTED LINE)
total_dollar_usage = df_sorted['wi ($)'].sum()

# Calculate percentage and cumulative percentage
df_sorted['% of Total Dollar Usage'] = (df_sorted['wi ($)'] / total_dollar_usage) * 100
df_sorted['Cumulative %'] = df_sorted['% of Total Dollar Usage'].cumsum()

# Add rank
df_sorted['Rank'] = df_sorted.index + 1

# Define the classification function
def classify_item(cumulative_percentage):
    if cumulative_percentage <= 80:
        return 'A'
    elif cumulative_percentage <= 95:
        return 'B'
    else:
        return 'C'

# Apply the classification
df_sorted['Class'] = df_sorted['Cumulative %'].apply(classify_item)

# Step 3: Display and Export the Results
print("--- Dollar-by-Value (DBV) Table ---")
print(df_sorted.to_string())

# Export the table to a CSV file for your submission
df_sorted.to_csv('Output_DBV_Table.csv', index=False)
print("\n[SUCCESS] Table has been exported to Output_DBV_Table.csv")

# Step 4: Generate and Save the Pareto Chart
fig, ax1 = plt.subplots(figsize=(12, 7))
ax1.set_title('Pareto Chart: Inventory Dollar-by-Value (DBV) Analysis', fontsize=16, pad=20)

# Bar plot for individual item contribution
ax1.bar(df_sorted['Item ID'], df_sorted['% of Total Dollar Usage'], color='c', label='Individual Item % Usage')
ax1.set_xlabel('Ranked Item ID', fontsize=12)
ax1.set_ylabel('% of Total Dollar Usage', color='c', fontsize=12)
ax1.tick_params(axis='y', labelcolor='c')

# Line plot for cumulative percentage on a second y-axis
ax2 = ax1.twinx()
ax2.plot(df_sorted['Item ID'], df_sorted['Cumulative %'], color='deeppink', marker='o', ms=5, label='Cumulative %')
ax2.set_ylabel('Cumulative % of Total Dollar Usage', color='deeppink', fontsize=12)
ax2.tick_params(axis='y', labelcolor='deeppink')
ax2.set_ylim(0, 105)

# Add cutoff lines and legend
ax2.axhline(y=80, color='darkgreen', linestyle='--', label='80% Cutoff (A-items)')
ax2.axhline(y=95, color='darkorange', linestyle=':', label='95% Cutoff (B-items)')
fig.legend(loc='upper right', bbox_to_anchor=(0.9, 0.9))
fig.tight_layout()

# Save the chart as an image file for your report
plt.savefig('Pareto_Chart.png', dpi=300)
print("[SUCCESS] Chart has been saved as Pareto_Chart.png")
plt.show()

# Step 5: Answer the Discussion Questions
print("\n--- Key Findings & Discussion ---")

# Top 20% Contribution
num_items = len(df_sorted)
top_20_percent_count = int(np.ceil(0.20 * num_items))
top_20_items_df = df_sorted.head(top_20_percent_count)
top_20_contribution = top_20_items_df['% of Total Dollar Usage'].sum()
print(f"1. Contribution of top 20% of items ({top_20_percent_count} items): {top_20_contribution:.2f}%")

# Bottom 50% Contribution
bottom_50_percent_count = int(np.floor(0.50 * num_items))
bottom_50_items_df = df_sorted.tail(bottom_50_percent_count)
bottom_50_contribution = bottom_50_items_df['% of Total Dollar Usage'].sum()
print(f"2. Contribution of bottom 50% of items ({bottom_50_percent_count} items): {bottom_50_contribution:.2f}%")