def least_operation(word1:str,word2:str):
    m,n=len(word1),len(word2)
    dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
    for i in range(m+1):
        dp[i][0]=i
    for j in range(n+1):
        dp[0][j]=j
    for i in range(1,m+1):
        for j in range(1,n+1):
            if word1[i-1]==word2[j-1]:#若末尾字母相等，等价于前面部分的替换次数
                dp[i][j]=dp[i-1][j-1]
            else:#如果末尾不等，尝试*插入，删除，替换*这3种操作
                dp[i][j]=min(dp[i][j-1],
                             dp[i-1][j-1],
                             dp[i-1][j])+1
    return dp[m][n]
word1 = "horse"
word2 = "ros"
print(least_operation(word1,word2))