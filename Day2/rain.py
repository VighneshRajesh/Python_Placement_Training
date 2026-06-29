#from 0 to 1 no rain
#from 1 to 5 light rain
#from 5 to 10 moderate rain
#more than 10 heavy rain
n=int(input("ENTER LITRES: "))
if (0<n<1):
    print("No Rain")
elif (1<n<5):
    print("Light Rain")
elif (5<n<10):
    print("Moderate Rain")
elif (n>10):
    print("Heavy Rain")
else:
    print("Invalid Input")
