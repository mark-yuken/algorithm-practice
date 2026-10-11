def permutations_wrong(nums:list[int],target:int):
    total=sum(nums)
    n=len(nums)
    if target>total:
        return 0
    dp=[[0 for _ in range(target+1)] for _ in range(n+1)]
    dp[0][0]=1
    for j in range(target+1):#即使把容器放在外面也不是排列，
                             #因为dp[i][j]的含义是从前i个中选，
                             #1+2和2+1 是同一个概念
        for i in range(1,n+1):
            dp[i][j]=dp[i-1][j]
            if j-nums[i-1]>=0:
                dp[i][j]+=dp[i][j-nums[i-1]]
    return dp[n][target]
def permutations(nums:list[int],target:int):#dp[i][j]天生不适合排列，用一维数组
    total = sum(nums)
    n = len(nums)
    if target > total:
        return 0
    dp=[0 for _ in range(target+1)]
    dp[0]=1
    for i in range(1,target+1):#容器在外
        for num in nums:
            if i-num>=0:
                dp[i]+=dp[i-num]
    return dp[target]

nums = [1,2,3]
target = 4
print(permutations_wrong(nums,target))
print(permutations(nums,target))


