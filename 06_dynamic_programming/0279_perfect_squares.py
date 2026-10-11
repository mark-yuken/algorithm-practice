def min_combinition(n:int):#类似于找零问题（322）
    perfect_squares=[]
    for i in range(int(n**0.5)+1):
        perfect_squares.append(i**2)
    dp=[float('inf')] * (n+1)
    dp[0]=0
    for i in range(1,n+1):
        for integer in perfect_squares:
            if integer <= i:
                dp[i]=min(dp[i],dp[i-integer]+1)
    return dp[n]
print(min_combinition(13))
