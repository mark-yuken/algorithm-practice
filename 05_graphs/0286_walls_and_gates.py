from collections import deque
def distance(rooms):#和rotting orange一样，从一个地方开始一层层地传播
    m,n=len(rooms),len(rooms[0])
    path=deque([])
    times=0
    deviation=[(-1,0),(1,0),(0,-1),(0,1)]
    def isvalid(i,j):
        if i in range(m) and j in range(n) and rooms[i][j]==2147483647:
            return True
        return False
    for i in range(m):
        for j in range(n):
            if rooms[i][j]==0:
                path.append((i,j))
    while path:
        times+=1
        for l in range(len(path)):
            i,j=path.popleft()
            for di,dj in deviation:
                if isvalid(i+di,j+dj):
                    rooms[i+di][j+dj]=times
                    path.append((i+di,j+dj))
    return
