products = [
    {"name": "Laptop", "price": 70000},
    {"name": "mobile", "price": 95000},
    {"name": "Tablet", "price": 75000},
    {"name": "Headphones", "price": 2000}
]

# define range
min_price = int(input("Enter min price: "))
max_price = int(input("Enter max price: "))

# filter products in range
filtered = [p for p in products if min_price <= p["price"] <= max_price]

# sort by price ascending
sorted_products = sorted(filtered, key=lambda x: x["price"])

# display result
for p in sorted_products:
    print(p["name"], "-", p["price"])