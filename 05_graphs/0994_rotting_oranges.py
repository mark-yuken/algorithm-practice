from collections import deque
def rotting(grid):
    m,n=len(grid),len(grid[0])
    times=0
    def isvalid(i,j):
        if i in range(m) and j in range(n) and grid[i][j]==1:
            return True
        return False
    deviation=[(-1,0),(1,0),(0,-1),(0,1)]
    #不能用dfs,dfs不能同时进行，会重复计数，只能用bfs
    rotted=deque([])
    fresh_left=0
    for i in range(m):
        for j in range(n):
            if grid[i][j]==2:
                rotted.append((i,j))
            elif grid[i][j]==1:
                fresh_left+=1
    while rotted:
        times+=1
        length=len(rotted)
        for loop in range(length):#通过控制处理批次来算times
            i,j=rotted.popleft()
            for di,dj in deviation:
                if isvalid(i+di,j+dj):
                    fresh_left-=1
                    rotted.append((i+di,j+dj))
                    grid[i+di,j+dj]=2
    return times if fresh_left==0 else -1
