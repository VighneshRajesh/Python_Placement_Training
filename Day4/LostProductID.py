products=input("enterthe list of product ID:").split(",")
all_ids=set(products)
duplicate_ids=set()
# find duplicate
for id in products:
    if products.count(id)>1:
        duplicate_ids.add(id)
lost_ids=all_ids-duplicate_ids
print("Lost product IDs are:",lost_ids)        