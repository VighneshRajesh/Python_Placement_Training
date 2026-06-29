#n=int(input("ENTER NUMBER: "))
n=6

#right angle triangle
#for i in range (0,n+1):
#    print("*"*i)

#inverted right angled triangle
#for i in range (n,0,-1):
#    print("*"*i)

#mirrored right angle triangle
# for i in range (1,n+1):
#     print(" "*(n-i)+ "*"*i)

#inverted mirrored right angle triangle
# for i in range (n,0,-1):
#     print(" "*(n-i)+ "*"*i)

# Butterfly
# for i in range(1,n+1):
#     print("*"*i + " "*(n-i)*2+"*"*i)
# for i in range(n-1,0,-1):
#     print("*"*i+" "*(n-i)*2+"*"*i)
    
#FLOYD's Traingle    
# c=1        
# for i in range(1,n+1):
#     for j in range(i):
#         print(c,end=" ")
#         c=c+1
#     print()      

# c="abcdefghijklmnopqrstuvxyz"        
# for i in range(1,n+1):
#     for j in range(0,i):
#         print(c[j],end=" ")
#     print()

#pyramid
# for i in range(n):
#     print(" "*(n-i-1),end="")
#     print("*"*(2*i+1))

#hourglass
# for i in range(n,1,-1):
    
#     print(" "*(n-i),end=" ")
#     print("*"*(2*i-1))
  
# for i in range(n):
#     print(" "*(n-i-1),end=" ")
#     print("*"*(2*i+1))

#diamond
# for i in range(n-1):
#     print(" "*(n-i-1),end=" ")
#     print("*"*(2*i+1))

# for i in range(n,0,-1):
    
#     print(" "*(n-i),end=" ")
#     print("*"*(2*i-1))
  
#hollow rectangle
#heart
# for i in range(n):
#     print(" "*(n-i-1)+"*"*(2*i+1)+" "*(n-i-1)*2+"*"*(2*i+1))
# for i in range(2*n-1,0,-1):
#     print(" "*(2*n-i-1),end=" ")
#     print("*"*(2*i-2))