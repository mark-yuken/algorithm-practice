def WordSearch(board,word):
    m,n=len(board),len(board[0])
    used=[[False for i in range(n)] for j in range(m)]
    def isvalid(i,j,ptr):#只检验了图形
        if ptr==0:
            return True
        if used[i][j]:
            return False
        if j>=1 and used[i][j-1]:
            return True
        if i>=1 and used[i-1][j]:
            return True
        if j<=n-2 and used[i][j+1]:
            return True
        if i<=m-2 and used[i+1][j]:
            return True
        return False
    def backtrace(ptr):
        if ptr==len(word)-1:
            for i in range(m):
                for j in range(n):
                    if board[i][j] == word[ptr]:
                        if isvalid(i, j, ptr):
                            return True
            return False
        for i in range(m):
            for j in range(n):
                if board[i][j]==word[ptr]:
                    if isvalid(i,j,ptr):
                        used[i][j]=True
                        if backtrace(ptr+1):
                            return True
                        used[i][j]=False
        return False
    return backtrace(0)
print(WordSearch([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]],"ABCCED"))