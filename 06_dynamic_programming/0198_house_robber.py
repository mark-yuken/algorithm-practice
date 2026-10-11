def max_money_from_robbery(nums:list):
    n=len(nums)
    dp=[0 for i in range(n)]
    dp[n-1]=nums[n-1]
    dp[n-2]=nums[n-2]
    dp[n-3]=nums[n-3]+nums[n-1]
    for i in range(n-4,-1,-1):
        dp[i]=nums[i]+max(dp[i+2],dp[i+3])
    return dp[0]
nums = [1,2,3,1]
nums2=[2,7,9,3,1]
print(max_money_from_robbery(nums2))