import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Setup parameters
n_rows = 500
sources = ['Facebook', 'Google Ads', 'Instagram', 'Amazon Advertising', 'TikTok']
campaign_types = ['Brand Awareness', 'User Acquisition', 'Token Drop', 'Loyalty Rewards']

data = {
    'Date': [datetime(2024, 1, 1) + timedelta(days=random.randint(0, 60)) for _ in range(n_rows)],
    'Campaign_Name': [f"{random.choice(campaign_types)} - {random.choice(['Q1', 'Sprint', 'Seasonal'])}" for _ in range(n_rows)],
    'Source': [random.choice(sources) for _ in range(n_rows)],
    'Spend': [round(random.uniform(50, 500), 2) for _ in range(n_rows)],
    'Clicks': [random.randint(500, 5000) for _ in range(n_rows)],
    'Wallet_Connects': [random.randint(10, 200) for _ in range(n_rows)],
    'Tokens_Claimed': [random.randint(5, 150) for _ in range(n_rows)]
}

df = pd.DataFrame(data)

# Add some "dirty" data to show cleaning skills later
df.loc[0:10, 'Source'] = df.loc[0:10, 'Source'].str.upper() # Uppercase
df.loc[11:20, 'Campaign_Name'] = df.loc[11:20, 'Campaign_Name'] + "   " # Trailing spaces

df.to_csv('smartmedia_campaign_data.csv', index=False)
print("Dataset 'smartmedia_campaign_data.csv' created successfully!")
