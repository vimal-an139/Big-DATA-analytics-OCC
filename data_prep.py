import pandas as pd
import numpy as np

# Generate sample raw data
np.random.seed(42)
num_rows = 1000000
categories = ['Electronics', 'Clothing', 'Books', 'Toys']
dates = pd.date_range(start='2020-01-01', periods=num_rows, freq='s')[:num_rows]
raw_df = pd.DataFrame({
    'date': dates,
    'category': np.random.choice(categories, num_rows),
    'sales': np.random.uniform(10, 1000, num_rows)
})

# Aggregate data: daily sales per category
raw_df['date_day'] = raw_df['date'].dt.date
aggregated_df = raw_df.groupby(['date_day', 'category'])['sales'].sum().reset_index(name='sales')

# Save aggregated data to CSV for dashboard use
aggregated_df.to_csv('aggregated_sales.csv', index=False)
print("Aggregated data saved to 'aggregated_sales.csv'")    