a=int(input("First number: "))
b=int(input("Second number: "))
c=int(input("Third number: "))
d=int(input("Fourth number: "))

if (a>b):
    if(a>c):
        if(a>d):
            print("First number is largest of four")
elif (b>c):
    if(b>d):
        print("Second number is largest of four")
elif (c>d):
    print("Third number is largest of four")
else:
    print("Fourth number is largest")