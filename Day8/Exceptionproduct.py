# n=[1,2,3,4]
# prefix=[1,1,2,6]
# suffix=[24,12,4,1]
# op=[24,12,8,6]
def productExceptSelf(nums):
    n=len(nums)
    answer=[1]*n
    prefix=1
    for i in range(n):
        answer[i]=prefix
        prefix=prefix*nums[i]
    suffix=1
    for i in range(n-1,-1,-1):
        answer[i]=answer*nums[i]*suffix
        suffix=suffix*nums[i]
                           
    return answer
nums=[1,2,3,4]
result=productExceptSelf(nums)
print(result)