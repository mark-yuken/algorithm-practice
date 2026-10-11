def num_of_means(n:int):
    dp=[0 for i in range(n+1)]#index:[0,1,2,~~,n]
    dp[n]=1
    dp[n-1]=2
    for i in range(n-2,0,-1):
        dp[i]=dp[i+1]+dp[i+2]
    return dp[1]
print(num_of_means(2))
