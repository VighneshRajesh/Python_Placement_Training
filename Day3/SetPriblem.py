numbers=list(map(int,input("enter the list of numbers:").split()))
if len(numbers)==len(set(numbers)):
    print(False)
else:
    print(True)
    
    
