
import pandas as pd

# Create January orders
jan = pd.DataFrame({
    'order_id': [1, 2],
    'customer_id': [101, 102],
    'amount': [500, 600]
})

jan.to_csv('january.csv', index=False)

# Create February orders
feb = pd.DataFrame({
    'order_id': [3, 4],
    'customer_id': [101, 103],
    'amount': [700, 300]
})

feb.to_csv('february.csv', index=False)

# Load monthly files
jan = pd.read_csv('january.csv')
feb = pd.read_csv('february.csv')

# Combine both datasets
combined = pd.concat([jan, feb], ignore_index=True)

print("Combined Orders:")
print(combined)

# Group by customer_id
result = combined.groupby('customer_id').agg(
    total=('amount', 'sum'),
    orders=('order_id', 'count')
)

print("\nMonthly Combined Aggregation:")
print(result)

 