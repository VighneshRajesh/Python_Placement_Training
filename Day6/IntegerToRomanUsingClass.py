class Conversion:
    def init_to_roman(self, num):
        romanValues=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
        intergers=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
        romanEquals=""
        
        for i in range(len(intergers)):
            while num >= intergers[i]:
                romanEquals += romanValues[i]
                num -= intergers[i]
        
        return romanEquals
    
#INPUT
num=int(input("Enter the number"))
obj=Conversion()
print(obj.init_to_roman(num))