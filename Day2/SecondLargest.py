a=int(input("First number: "))
b=int(input("Second number: "))
c=int(input("Third number: "))
if(a>b and a>c):
    if(b>c):
        print("b is second largest")
    else:
        print("c is second largest")
elif(b>a and b>c):
    if(a>c):
        print("a is second largest")
    else:
        print("c is second largest")
elif(c>a and c>b):
    if(a>b):
        print("a is second largest")
    else:
        print("b is second largest")
else:
    print("Invalid")