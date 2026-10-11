def FloodFill(graph,sr,sc,color):
    m,n=len(graph),len(graph[0])
    used=[[False for i in range(n)] for j in range(m)]
    temp=graph[sr][sc]
    def dfs(i,j):
        if i not in range(m) or j not in range(n):
            return
        if used[i][j] or graph[i][j]!=temp:
            return
        used[i][j]=True
        graph[i][j]=color
        dfs(i-1,j)
        dfs(i+1,j)
        dfs(i,j+1)
        dfs(i,j-1)
        return
    dfs(sr,sc)
graph=[[1,1,1],
         [1,1,0],
         [1,0,1]]
FloodFill(graph,1,1,2)
print(graph)