def longest_increasing(nums:list[int]):
    n=len(nums)
    dp=[0 for _ in range(n+1)]
    dp[1]=1
    for i in range(2,n+1):
        if nums[i-1]>nums[i-2]:
            dp[i]=dp[i-1]+1
        else:
            dp[i]=dp[i-1]
    return dp[n]
nums = [10,9,2,5,3,7,101,18]
nums2=[7,7,7,7]
print(longest_increasing(nums))