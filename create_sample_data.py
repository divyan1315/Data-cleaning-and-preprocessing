import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Create sample customer personality dataset
np.random.seed(42)
n_rows = 1000

data = {
    'ID': range(1, n_rows + 1),
    'Year_Birth': np.random.randint(1940, 2005, n_rows),
    'Education': np.random.choice(['Basic', 'High School', 'Associate', 'Bachelor', 'Master', 'PhD'], n_rows),
    'Marital_Status': np.random.choice(['Single', 'Married', 'Together', 'Divorced', 'Widow', 'Alone', 'Absurd', 'Yo'], n_rows),
    'Income': np.random.normal(60000, 30000, n_rows),
    'Dt_Customer': [datetime.now() - timedelta(days=int(x)) for x in np.random.uniform(1, 730, n_rows)],
    'MntWines': np.random.randint(0, 1000, n_rows),
    'MntFruits': np.random.randint(0, 500, n_rows),
    'MntMeatProducts': np.random.randint(0, 800, n_rows),
    'MntFishProducts': np.random.randint(0, 600, n_rows),
    'MntSweetProducts': np.random.randint(0, 400, n_rows),
    'MntGoldProds': np.random.randint(0, 300, n_rows),
    'Recency': np.random.randint(0, 100, n_rows),
}

# Add some missing values
for col in ['Income']:
    missing_idx = np.random.choice(n_rows, size=50, replace=False)
    data[col][missing_idx] = np.nan

df = pd.DataFrame(data)
df.to_csv('marketing_campaign.csv', sep='\t', index=False)
print("Sample dataset created: marketing_campaign.csv")
