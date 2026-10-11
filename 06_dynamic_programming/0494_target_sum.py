def sum_ways(nums:list[int],target:int):
    sums=sum(nums)
    if abs(target)>sums:
        return 0
    n=len(nums)
    dp=[[0 for _ in range(2*sums+1)] for _ in range(n+1)]
    dp[0][sums]=1
    #dp[n][0]=1
    #dp[n][2*sums]=1
    for i in range(1,n+1):
        for j in range(2*sums+1):
            if i==0 and j==sums:
                continue
            if j-nums[i-1]>=0 :#下面这两个条件要分开来判断，二者是独立的
                dp[i][j]+=dp[i-1][j-nums[i-1]]
            if j+nums[i-1]<=2*sums:
                dp[i][j]+=dp[i-1][j+nums[i-1]]

    return dp[n][target+sums]
nums = [1,1,1,1,1]
target = 3
nums2=[1,1]
target2=2
print(sum_ways(nums2,target2))