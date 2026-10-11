def IslandNums(graph):
    m,n=len(graph),len(graph[0])
    used=[[False for i in range(n)] for j in range(m)]
    def dfs(i,j):#用来把一个岛屿上的1全部标记为used
        if i not in range(m) or j not in range(n):
            return
        if graph[i][j]==0 or used[i][j]:
            return
        used[i][j]=True
        dfs(i+1,j)
        dfs(i-1,j)
        dfs(i,j+1)
        dfs(i,j-1)
        return
    res=0
    for r in range(m):
        for col in range(n):
            if graph[r][col]==1 and not used[r][col]:
                res+=1
                dfs(r,col)#标记整个岛屿
    return res
graph=[[1,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]
print(IslandNums(graph))