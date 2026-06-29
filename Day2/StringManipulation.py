n="vighnesh"
l=len(n)
mid=l//2
f=n[:mid]
s=n[mid:]
rf=f[::-1]
rs=s[::-1]   
print(rf+rs)