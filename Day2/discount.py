#more than or qual to 15 people means 20%discount
#student has 5%discount
n=int(input("ENTER NUMBER OF PERSONS EXCLUDING STUDENTS: "))
s=int(input("ENTER NUMBER OF STUDENTS: "))
t=200

if n>15 and s>0:
    sum=t*n*s
    d=sum*0.20
    sd=0.05*s
    total=sum-d-sd
    print("20% Discount per person and 5% for a student,so total amount is:",total)
    print("Student discount is:",sd)
    print("discount of person is:",d)
    
elif n<=15 and s>0:
    sum=t*n*s
    sd=s*0.05
    total=sum-sd
    print("5% Discount for students,so total amount is:",total)
    
elif n>15:
    sum=t*n
    d=sum*0.20
    total=sum-d
    print("20% Discount per person,so total amount is:",total)

elif n<=15 and s==0:
    total=t*n
    print("No Discount,so total amount is:",total)
else:
    print("No Discount")