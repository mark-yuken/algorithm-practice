def Nqueens(n):
    res=[]
    def isValid(i,j,temp):
        for x in range(n):
            for y in range(n):
                if temp[x][y]=='Q':
                    if x==i or y==j or abs(x-i)==abs(y-j):
                        return False
        return True
    def backtrace(row,template):#template也可以放在backtrace外面
        if row==n:
            res.append([row[:] for row in template])
            return
        for row in range(row+1,n):#这有点像组合问题，但是结束条件没写对，导致出现了很多没放满n个Q的解
            for col in range(n):
                if template[row][col]=='.' and isValid(row,col,template):
                    template[row][col]='Q'
                    backtrace(row+1,template)
                    template[row][col]='.'

    backtrace(0,[['.'for i in range(n)]for j in range(n)])
    return res
print(Nqueens(4))