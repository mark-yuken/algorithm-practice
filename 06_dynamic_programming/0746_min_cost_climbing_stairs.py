def min_cost(cost:list):
    n=len(cost)
    dp=[0]* (n+1)
    dp[2]=cost[1]
    for i in range(2,n+1):
        dp[i]=min(dp[i-1]+cost[i-1],dp[i-2]+cost[i-2])
    return dp[n]
cost = [1,100,1,1,1,100,1,1,100,1]
cost2=[10,15,20]
print(min_cost(cost))
