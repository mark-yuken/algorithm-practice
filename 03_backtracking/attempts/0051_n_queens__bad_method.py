def Nqueens(n):
    res=[]
    def isValid(i,j,temp):
        for x in range(n):
            for y in range(n):
                if temp[x][y]=='Q':
                    if x==i or y==j or abs(x-i)==abs(y-j):
                        return False
        return True

    def backtrace(r,template):
        counter=0
        for i in range(n):
            for j in range(n):
                if template[i][j]=='Q':
                    counter+=1
        if counter==n:
            res.append([row[:] for row in template])
            return
        for row in range(r,n):
            for col in range(n):
                if template[row][col]=='.' and isValid(row,col,template):
                    template[row][col]='Q'
                    backtrace(r+1,template)
                    template[row][col]='.'

    backtrace(0,[['.'for i in range(n)]for j in range(n)])
    return res
print(Nqueens(4))