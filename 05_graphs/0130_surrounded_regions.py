def capture(board):#totally wrong
    m,n=len(board),len(board[0])
    visited=[[False] for i in range(m) for j in range(n)]

    def is_safe(i,j):
        deviation=[(-1,0),(1,0),(0,-1),(0,1)]
        for di,dj in deviation:
            if  not i+di in range(m) or not j+dj in range(n):
                return False
        return True
    def dfs(i,j):
        if board[i][j]=='X':
            return False
        if not visited[i][j] and is_safe(i,j):
            res=dfs(i-1,j) or dfs(i+1,j) or dfs(i,j-1) or dfs(i,j+1)
            if res:
                board[i][j]='O'
                return True
            return False
        return False

def capture_forward(board):#把被surrounded的region覆写
    m, n = len(board), len(board[0])
    visited = [[False] * n for _ in range(m)]
    deviation = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    def dfs(i,j,region:list):
        if i not in range(m) or j not in range(n):
            return True
        if visited[i][j] or board[i][j]=='X':
            return False
        visited[i][j]=True
        res=False
        region.append((i, j))#修改外部的region
        for di,dj in deviation:#必须用循环，不能用or语句，or会短路求值，影响4个方向的遍历
            if dfs(i+di,j+dj,region):#列表默认是传引用，不发生拷贝
                res=True
        return res
    for i in range(m):
        for j in range(n):
            if board[i][j]=='O':
                region=[]
                if not dfs(i,j,region):
                    for x,y in region:
                        board[x][y]='X'

def capture_advanced_backward(board):#先找没有被surrounded的格子，再由之开始淹没
    m, n = len(board), len(board[0])
    deviation = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    def dfs(i,j):
        if not i in range(m) or not j in range(n):
            return
        if board[i][j]=='O':
            board[i][j]='S'
            for di,dj in deviation:
                dfs(i+di,j+dj)
    #检查边界
    for i in range(m):
        dfs(i, 0)
        dfs(i, n - 1)
    for j in range(n):
        dfs(0, j)
        dfs(m - 1, j)
    for i in range(m):
        for j in range(n):
            if board[i][j]=='O':
                board[i][j]='X'
            if board[i][j]=='S':
                board[i][j]='O'

