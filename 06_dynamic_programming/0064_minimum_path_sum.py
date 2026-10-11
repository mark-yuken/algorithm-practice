def dynmic_p(grid:list[list[int]]):
    m,n=len(grid),len(grid[0])
    dp=[[float('inf') for _ in range(n+1)] for _ in range(m+1)]
    dp[1][1]=grid[0][0]
    for i in range(1,m+1):
        for j in range(1,n+1):
            if i==1 and j==1:
                continue
            dp[i][j]=grid[i-1][j-1]+min(dp[i-1][j],dp[i][j-1])
    return dp[m][n]
grid=[[1,3,1],[1,5,1],[4,2,1]]
grid2=[[1,1],[1,1]]
print(dynmic_p(grid))