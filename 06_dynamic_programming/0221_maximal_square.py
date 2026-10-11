def dymnic_p(matrix:list[list[str]]):
    m,n=len(matrix),len(matrix[0])
    #这里dp[i][j]的含义是：以 (i,j) 为右下角的最大正方形边长
    dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
    max_size=0
    for i in range(m+1):
        for j in range(n+1):
            if matrix[i-1][j-1]=='1':
                dp[i][j]=1+min(dp[i-1][j-1],dp[i-1][j],dp[i][j-1])
                max_size=max(max_size,dp[i][j])
    return max_size**2
matrix=[["1","0","1","0","0"],
        ["1","0","1","1","1"],
        ["1","1","1","1","1"],
        ["1","0","0","1","0"]]
print(dymnic_p(matrix))