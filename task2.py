
#Function with default argument

def apply_discount(price, discount=10):
    final_price = price - (price * discount / 100)
    return final_price


print("apply_discount(1000) ->", apply_discount(1000))
print("apply_discount(1000, 25) ->", apply_discount(1000, 25))


#Function using *args

def total(*args):
    return sum(args)


print("total(5, 10, 15) ->", total(5, 10, 15))


# Function using **kwargs

def describe(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


print("\nDescription:")
describe(name="Laptop", price=50000, brand="Dell")


# Original prices list

prices = [500, 1200, 800, 2500, 300]

print("\nOriginal prices:", prices)


# List comprehension

above_1000 = [price for price in prices if price > 1000]

print("Above 1000:", above_1000)


# map() with lambda to add 18% GST

gst_prices = list(map(lambda price: round(price * 1.18, 2), prices))

print("With GST:", gst_prices)


#filter() to keep prices below 1000

below_1000 = list(filter(lambda price: price < 1000, prices))

print("Below 1000:", below_1000)



# using while loop
sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0
i = 0

while i < len(sales):

    x = sales[i]
    i += 1

    if x <= 0:
        print("Skipped invalid value", x)
        continue

    total += x

    print("Added", x, "total", total)

    if total > 30000:
        break 
