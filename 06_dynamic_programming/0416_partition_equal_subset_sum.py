def bipartition(nums:list[int]):
    total=sum(nums)
    if total%2==1:
        return 'false'
    n=total//2
    dp=[False for _ in range(n+1)]
    dp[0]=True
    for num in nums:
        for i in range(n,num-1,-1):
            dp[i]=dp[i] or dp[i-num]
    return dp[n]
nums = [1,5,11,5]
print(bipartition(nums))