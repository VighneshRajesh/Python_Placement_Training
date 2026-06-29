#Method Overloading in Python
# Function with same name inside

class Demo:
    # def add(self,a):
    #     print(a)
        
    # def add(self,a,b):
    #     print(a+b)
        
    def add(self,*numbers):
        print(sum(numbers))
#MAIN
obj=Demo()
obj.add(8,9,9,0)
obj.add(10)
obj.add(10,20)