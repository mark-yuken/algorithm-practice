def findpath(graph):
    res=[]
    n=len(graph)
    visited=[False]*n#we can also use set() to memory those visited nodes, it will occupy less room
    visited[0]=True#0 is the head, it has been visited
    def dfs(node,path):
        if node==n-1:
            res.append(path[:])
            return
        for neighbour in graph[node]:
            if not visited[neighbour]:
                visited[neighbour]=True
                dfs(neighbour,path+[neighbour])
                visited[neighbour]=False
        return
    dfs(0,[0])
    return res
graph=[[1,2],[2,3],[1,3],[]]
print(findpath(graph))