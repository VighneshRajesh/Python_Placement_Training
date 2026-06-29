products=input("Enter product IDs separated by commas: ").split(",")
all_ids=set(products)
duplicate_ids=set()
for id in products:
    if id in duplicate_ids:
        continue
    if products.count(id) > 1:
        duplicate_ids.add(id)
print("Duplicate product IDs:", duplicate_ids)
#this is wrong