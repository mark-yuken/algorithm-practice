def dynmic_p(obstacleGrid:list[list[int]]):
    m,n=len(obstacleGrid),len(obstacleGrid[0])
    dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
    dp[1][1]=1
    for i in range(1,m+1):
        for j in range(1,n+1):
            if obstacleGrid[i-1][j-1]==1:
                continue
            if i==1 and j==1:
                continue
            dp[i][j]=dp[i-1][j]+dp[i][j-1]
    return dp[m][n]
obstacleGrid=[[0,0,0],[0,1,0],[0,0,0]]
obstacleGrid2=[[0,1],[0,0]]
print(dynmic_p(obstacleGrid))