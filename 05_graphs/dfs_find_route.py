def findroute(graph,src,dst):
    def backtrace(node):
        if node==dst:
            return True
        for i in graph[node]:
            if backtrace(i):
                return True
        return False
    return backtrace(src)
print(findroute({0:[1], 1:[], 2:[3], 3:[]},2,3))