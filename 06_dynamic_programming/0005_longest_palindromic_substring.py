def longest_palindromic(s:str):
    n=len(s)
    dp=[[False for _ in range(n)] for _ in range(n)]
    for i in range(0,n-1):
        dp[i][i+1]=True
    max_len=1
    res=''
    for i in range(n):
        for j in range(i+1,n):
            if s[i]==s[j]:
                dp[i][j]=dp[i+1][j-1]
                if j==i+1:
                    dp[i][j]=True
                if max_len < j - i+1:
                    res = s[i:j+1]
                    max_len=j-i
            else:
                dp[i][j]=False


    return res
s="babad"
s2="cbbd"
print(longest_palindromic(s))