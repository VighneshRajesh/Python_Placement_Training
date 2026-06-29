n=input("Enter the number: ")
increasing=True
decreasing=True
for i in range (len(n)-1):
    #Is INcreasing or not
    if int(n[i+1])!=int(n[i])+1:
        increasing=False
    if int(n[i+1])!=int(n[i])-1:
        decreasing=False
if increasing:
    print("increasing fancy number")
elif decreasing:
    print("decreasing fancy number")
else:
    print("Not a fancy number")