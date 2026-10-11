def ones_and_zeros(strs:list[str],m:int,n:int):#0/1背包；
    length=len(strs)
    dp=[[0 for _ in range(n+1)] for _ in range(m+1) ]
    dp[0][0]=0
    for str in strs:#组合，物品放在外面
        zero_num=str.count('0')
        one_num=str.count('1')
        for i in range(m,0,-1):#倒序防止重复选
            for j in range(n,0,-1):
                if i-zero_num>=0 and j-one_num>=0:
                    dp[i][j]=max(dp[i][j],dp[i-zero_num][j-one_num]+1)
    return dp[m][n]
strs = ["10","0001","111001","1","0"]
m = 5
n = 3
strs2 = ["10","0","1"]
m2 = 1
n2 = 1
print(ones_and_zeros(strs2,m2,n2))