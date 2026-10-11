from collections import deque
def can_flow_to_both(height):#唯一的问题在于极端情况下40k的递归深度可能爆栈，可以换bfs试试
    m,n=len(height),len(height[0])
    deviation=[(-1,0),(1,0),(0,-1),(0,1)]
    def is_valid(i,j,last_value,state):
        if not (0<=i<m and 0<=j<n):
            return False
        if state[i][j]==1:
            return False
        if height[i][j]<last_value:
            return False
        return True
    def reversed_flood(i,j,state):
        state[i][j]=1
        for di,dj in deviation:
            if is_valid(i+di,j+dj,height[i][j],state):
                reversed_flood(i+di,j+dj,state)
    state_one=[[0]*n for _ in range(m)]
    state_two=[[0]*n for _ in range(m)]
    for i in range(m):
        reversed_flood(i,0,state_one)
        reversed_flood(i,n-1,state_two)
    for j in range(n):
        reversed_flood(0,j,state_one)
        reversed_flood(m-1,j,state_two)
    res=[]
    for i in range(m):
        for j in range(n):
            if state_one[i][j]==state_two[i][j]==1:
                res.append((i,j))
    return res

def bfs_version(height):#最好能把每次的BFS用一个函数封装
    m, n = len(height), len(height[0])
    deviation = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue=deque([(i,0) for i in range(m)] + [(0,j) for j in range(n)])
    visited1=[[False for i in range(n)] for j in range(m)]
    def isValid(x,y,a,b,num):
        if not (0<=x < m and 0<=y <n):
            return False
        if num==1:
            if visited1[x][y]:
                return False
        elif num==2:
            if visited2[x][y]:
                return False
        if height[x][y]<height[a][b]:
            return False
        return True
    while queue:
        x, y=queue.popleft()
        visited1[x][y]=True
        for dx, dy in deviation:
            if isValid(x+dx, y+dy,x,y,1):
                queue.append((x+dx, y+dy))
                visited1[x+dx][y+dy]=True

    queue = deque([(i, n-1) for i in range(m)] + [(m-1, j) for j in range(n)])
    visited2 = [[False for i in range(n)] for j in range(m)]
    while queue:
        x, y=queue.popleft()
        visited2[x][y] = True
        for dx, dy in deviation:
            if isValid(x+dx, y+dy,x,y,2):
                queue.append((x+dx, y+dy))
                visited2[x+dx][y+dy]=True
    res=[]
    for i in range(m):
        for j in range(n):
            if visited1[i][j] and visited2[i][j]:
                res.append((i,j))
    return res