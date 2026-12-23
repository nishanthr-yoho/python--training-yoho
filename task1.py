
# variables of different data types

a = 100  #int
b = 25.5  #flot
c = "Sales Report" #str
d = [12000, 0, 8500, 15000, -200, 9800] #lst
e = {"January": 12000, "February": 8500}#dict
f = {10, 20, 30} #set
g = (100, 200, 300)# tuple

#Printing values and their data types

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))
print(g, type(g))

#Sales calculation

sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0

# Loop through sales(Skip zero and negative values)

for x in sales:

    if x <= 0:
        print("Skipped invalid value", x)
        continue

 # Add valid sales
    total = total + x

    print("Added", x, "total", total)

# Stop when total exceeds 30000
    if total > 30000:
        break

# Check target

if total > 30000:
    print("Target reached. Stopped at", total)

elif total == 30000:
    print("Target reached exactly")

else:
    print("Target not reached")
