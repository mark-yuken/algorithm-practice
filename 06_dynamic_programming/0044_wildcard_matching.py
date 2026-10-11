def WildcardMatching(s,p):
    m=len(s)
    n=len(p)
    sp=[[False for i in range(0,n+1)] for j in range(0,m+1)]
    sp[0][0]=True
    for i in range(1,n+1):
        flag=True
        for j in range(0,i):
            if p[j] != '*':
                flag=False
                break
        if flag:
            sp[0][i]=True
    for i in range(1,m+1):
        for j in range(1,n+1):
            if p[j-1]==s[i-1] or p[j-1]=='?':
                sp[i][j]=sp[i-1][j-1]
            elif p[j-1]=='*':
                sp[i][j]=sp[i-1][j] or sp[i][j-1]
    return sp[m][n]
s=input("Input the string:")
p=input("Input the pattern:")
print(WildcardMatching(s,p))