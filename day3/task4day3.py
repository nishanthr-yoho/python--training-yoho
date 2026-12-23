
import pandas as pd

# 1. Load and clean orders data
orders = pd.read_csv('orders.csv')

# Remove duplicates
orders = orders.drop_duplicates()

# Fill missing amount with median
orders['amount'] = orders['amount'].fillna(
    orders['amount'].median()
)

# Change data types
orders['order_id'] = orders['order_id'].astype(str)
orders['amount'] = orders['amount'].astype(float)

# 2. Create customers.csv
customers_data = {
    'customer_id': [101, 102, 103, 105],
    'name': ['Arun', 'Priya', 'Rahul', 'Divya'],
    'city': ['Chennai', 'Mumbai', 'Chennai', 'Bangalore']
}

customers = pd.DataFrame(customers_data)

# Save and load customers.csv
customers.to_csv('customers.csv', index=False)
customers = pd.read_csv('customers.csv')

# 3. INNER JOIN
inner_join = pd.merge(
    orders,
    customers,
    on='customer_id',
    how='inner'
)

print("Inner Join:")
print(inner_join)
print("Inner join rows:", len(inner_join))

# 4. LEFT JOIN
left_join = pd.merge(
    customers,
    orders,
    on='customer_id',
    how='left',
    indicator=True
)

# Find customers without orders
no_orders = left_join[left_join['_merge'] == 'left_only']

print("\nCustomers with no orders:")
print(no_orders[['customer_id', 'name']])

# 5. OUTER JOIN
outer_join = pd.merge(
    orders,
    customers,
    on='customer_id',
    how='outer',
    indicator=True
)

# Find orders without customer records
no_customer = outer_join[
    outer_join['_merge'] == 'left_only'
]

print("\nOrders without customer records:")
print(no_customer[['customer_id', 'order_id']])
