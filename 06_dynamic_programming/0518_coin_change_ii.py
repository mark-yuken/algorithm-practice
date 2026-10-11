def diff_means(amount:int,coins:list[int]):
    total=sum(coins)
    n=len(coins)
    if amount>total:
        return 0
    dp=[[0 for _ in range(amount+1)] for _ in range(n+1)]
    dp[0][0]=1 #coins里面的前i个
    for i in range(1, n + 1):#组合,完全背包
        for j in range(amount+1):
            dp[i][j]=dp[i-1][j]
            if j-coins[i-1]>=0:
                dp[i][j]+=dp[i][j-coins[i-1]]#不是+=dp[i-1][j-coins[i-1]]
    return dp[n][amount]
def dynmic_p(amount:int,coins:list[int]):
    total = sum(coins)
    n = len(coins)
    if amount > total:
        return 0
    dp=[0 for _ in range(amount+1)]
    dp[0]=1
    for coin in coins:#组合问题，coin放最外层循环
        for i in range(1, amount + 1):
            if i-coin>=0:
                dp[i]+=dp[i-coin]
    return dp[amount]

amount = 5
coins = [1,2,5]
print(diff_means(amount,coins))
print(dynmic_p(amount,coins))

