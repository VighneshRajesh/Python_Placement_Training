inputRoman=int(input("enter the Roman valuer"))
romanDict = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}  
total=0
for i in range(len(inputRoman)-1):
    if romanDict[inputRoman[i]]<romanDict[inputRoman[i+1]]:
        total-=romanDict[inputRoman[i]]
    else:
        total+=romanDict[inputRoman[i]]
total+=romanDict[inputRoman[-1]]
print(total)