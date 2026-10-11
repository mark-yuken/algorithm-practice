def subset_num(s:str,t:str):
    m,n=len(s),len(t)
    dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
    for i in range(m+1):
        dp[i][0]=1#要选出空集，只能是空集，而空集只有1个
    for i in range(1,m+1):
        for j in range(1,n+1):
            if s[i-1]==t[j-1]:
                dp[i][j]=dp[i-1][j-1]+dp[i-1][j]
            else:
                dp[i][j]=dp[i-1][j]
    return dp[m][n]
s = "rabbbit"
t = "rabbit"
print(subset_num('a','a'))