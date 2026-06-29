#output as list
#to find square of a list of numbers using lambda function
x=input("Enter numbers separated by space: ")
numbers=list(map(int,x.split()))
y=lambda x:x**2
squared_numbers=list(map(y,numbers))
print(squared_numbers)