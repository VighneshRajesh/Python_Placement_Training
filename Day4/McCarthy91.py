def mcCarthy(n):
    if n>100:
        return n-10
    else:
        return mcCarthy(mcCarthy(n+11))
#Driver code
n=int(input("Enter a number:"))
print("Number:",mcCarthy(n))    