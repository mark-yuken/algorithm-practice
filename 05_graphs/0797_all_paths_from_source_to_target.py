def findPath(graph):
    res=[]
    n=len(graph)
    def dfs(node,path):
        if node==n-1:
            res.append(path[:])
            return
        for x in graph[node]:
            dfs(x,path+[x])
        return
    dfs(0,[0])
    return res
graph=[[1,2],[3],[3],[]]
print(findPath(graph))