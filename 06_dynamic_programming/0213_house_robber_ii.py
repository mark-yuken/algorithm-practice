def max_money(nums:list):#相比198就是多了一个首尾约束，要么选尾不选首，要么选首不选尾
    if len(nums)==3:
        return max(nums)
    def sub_rob(nums,switch):#switch相当于偏移
        n=len(nums)

        dp = [0 for i in range(n)]
        n -= switch
        dp[n - 1] = nums[n - 1]
        dp[n - 2] = nums[n - 2]
        dp[n - 3] = nums[n - 3] + nums[n - 1]
        for i in range(n - 4, 0-switch, -1):
            dp[i] = nums[i] + max(dp[i + 2], dp[i + 3])
        return dp[1-switch]
    return max(sub_rob(nums,0),sub_rob(nums,1))

def max_money_advanced(nums:list):
    def rob_line(lst: list):
        n=len(lst)
        dp=[0 for i in range(n+1)]
        dp[1]=lst[0]
        for i in range(2,n+1):
            dp[i]=max(lst[i-1]+dp[i-2],dp[i-1])
        return dp[n]
    return max(rob_line(nums[1:]),rob_line(nums[:-1]))

nums = [1,2,3,1]
nums2=[1,2,3]
nums3=[2,3,2]
print(max_money_advanced(nums2))

