items = [["Laptop", 800],
         ["Mobile", 400],
         ["TV", 600],
         ["Headphones", 100]]

sortBy = input("Enter sorting criteria (key/price): ")

if sortBy == "key":
    result = sorted(items, key=lambda x: x[0])
elif sortBy == "price":
    result = sorted(items, key=lambda x: x[1])
else:
    print("Invalid sorting criteria")
    result = []

print("Sorted Catalog:")
for item in result:
    print(item)