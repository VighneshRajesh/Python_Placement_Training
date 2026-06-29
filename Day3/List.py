# nums=list(map(int,input("Enter numbers separated by space: ").split( )))
# even=0
# odd=0
# for num in nums:
#     if num%2==0:
#         even+=1
#     else:
#         odd+=1
# print("Even numbers:", even)
# print("Odd numbers:", odd)
l=[(1,2,3),(4,5,6),(7,8,9)]
k=1
mul=1
for i in l:
    mul=mul*i[k]
print(mul)
''