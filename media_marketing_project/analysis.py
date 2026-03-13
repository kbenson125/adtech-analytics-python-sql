import pandas as pd

# 1. Load and Clean (Addressing the "Clean, transform, and curate data" requirement)
df = pd.read_csv('smartmedia_campaign_data.csv')

# Standardize columns (The fix we learned earlier!)
df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
df['source'] = df['source'].str.lower().str.strip()

# 2. Engineering New Metrics (Addressing "Uncover insights/define performance metrics")
# Cost Per Wallet Connect (CPWC)
df['cpwc'] = df['spend'] / df['wallet_connects']

# Token Claim Rate (Conversion from Wallet Connect to Action)
df['claim_rate'] = (df['tokens_claimed'] / df['wallet_connects'])

# 3. Aggregation for Reporting
source_performance = df.groupby('source').agg({
    'spend': 'sum',
    'wallet_connects': 'sum',
    'tokens_claimed': 'sum',
    'cpwc': 'mean'
}).sort_values(by='tokens_claimed', ascending=False)

print("--- Campaign Performance by Source ---")
print(source_performance)

# Save for Tableau/SQL
df.to_csv('cleaned_smartmedia_data.csv', index=False)
