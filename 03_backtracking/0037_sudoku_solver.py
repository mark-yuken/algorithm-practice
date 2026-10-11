def Slover(borad):
    n=len(borad)
    def isVaild(i,j,x):
        subrow,subcol=i//3,j//3
        subbox=[borad[z][t] for z in range(subrow*3,subrow*3+3) for t in range(subcol*3,subcol*3+3)]
        if x in borad[i] or x in [borad[z][j] for z in range(n)] or x in subbox:
            return False
        return True
    def backtrace():
        flag=True#verify whether we fill the borad out
        for i in range(n):
            for j in range(n):
                if borad[i][j]=='.':
                    flag=False
                    break
            if not flag:
                break
        if  flag:
            return True#
        for i in range(n):
            for j in range(n):
                if borad[i][j]=='.':
                    for x in '123456789':
                        if isVaild(i,j,x):
                            borad[i][j]=f'{x}'
                            if backtrace():
                                return True
                            borad[i][j]='.'
                        else:
                            continue
                    return False
    backtrace()
    return borad
borad=[["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
print(Slover(borad))