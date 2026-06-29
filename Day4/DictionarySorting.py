products=eval(input("enter the dicitonary"))
choice=input("KEY/PRICE")
def get_value(item):
    return item[1]  
if choice=="KEY":
    sorted_dic=dict(sorted(products.items()))
    print("sorted dictionary:",sorted_dic)
elif choice=="PRICE":
    sorted_dic=dict(sorted(products.items(),key=get_value))
    print(sorted_dic)
else:
    print("invalid choice")    
    
    
    
    