def nonexsist(graph):#缺少剪枝，并且在查找邻居的时候极慢（应当使用邻接表）
    visited=set()
    def dfs(node):
        if node in visited:
            return False
        for item in graph:
            if item[1]==node:
                visited.add(node)
                if not dfs(item[0]):
                    return False
                visited.remove(node)
        return True
    for item in graph:
        if not dfs(item[1]):
            return False
    return True
graph=[[1, 0], [2, 1], [0,2]]
print(nonexsist(graph))