nums={3,2,4}   #Two sums
target=6
d={}
for i in range(len(nums)):
    complement=target-nums
    
    if complement in d:
        print([d[complement],i])
        
    d[nums]=i    