
import pandas as pd

# 1. Create orders.csv
data = {
    'order_id': [1, 2, 3, 3, 4, 5],
    'customer_id': [101, 102, 101, 101, 103, 104],
    'amount': [500, None, 700, 700, 300, 900]
}

df = pd.DataFrame(data)

# Save data into CSV
df.to_csv('orders.csv', index=False)

# 2. Load the CSV file
df = pd.read_csv('orders.csv')

# 3. Find missing values
print("Missing:")
print(df.isna().sum())

# 4. Find duplicate rows
print("\nDuplicates:", df.duplicated().sum())

# 5. Remove duplicate rows
df = df.drop_duplicates()

# 6. Find median and fill missing amount
median_value = df['amount'].median()
print("\nMedian used:", median_value)

df['amount'] = df['amount'].fillna(median_value)

# 7. Convert data types
df['amount'] = df['amount'].astype(float)
df['order_id'] = df['order_id'].astype(str)

# 8. Group by customer_id and aggregate
result = df.groupby('customer_id').agg(
    total=('amount', 'sum'),
    orders=('order_id', 'count')
)

# 9. Print result
print("\n", result)
