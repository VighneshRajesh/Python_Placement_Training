numbers=list(map(int, input("Enter the numbers separated by space: ").split()))

if len(numbers) != len(set(numbers)):
    print(False)
else:
    print(True) 