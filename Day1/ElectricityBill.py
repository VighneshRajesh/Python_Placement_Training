#n=45
#n**2=2025
#20+25=45
#keprekar number

n=297
s=n**2
k=str(s)

first=k[0]
second=k[1:]
f=int(first)
s=int(second)
sum=f+s


first1=k[:2]
second1=k[2:]
f1=int(first1)
s1=int(second1)
sum1=f1+s1


first2=k[:3]
second2=k[3:]
f2=int(first2)
s2=int(second2)
sum2=f2+s2

if n==sum:
    print("it is keprekar number")
    print(first,"+",second)
elif n==sum1:
    print("it is keprekar number")
    print(first1,"+",second1)
elif n==sum2:
    print("it is keprekar number")
    print(first2,"+",second2)
else:
    print("not keprekar")