#McCarthy
#num>100
def McCarthy(num):
    if num > 100:
        return num - 10
    else:
        return McCarthy(McCarthy(num + 11))
n=int(input("Enter a number: "))
print(McCarthy(n))