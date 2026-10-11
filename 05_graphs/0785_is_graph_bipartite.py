from collections import deque
def bipartite(graph):
    n=len(graph)
    state=[0 for i in range(n)]#0-not visited;1-color1;2-color2
    def bfs(node):
        queue=deque([(node,1)])
        while queue:
            curr,color=queue.popleft()
            for nei in graph[curr]:
                if state[nei]==color:
                    return False
                if state[nei]==0:
                    state[nei] = 2 if color == 1 else 1
                    queue.append((nei,state[nei]))
        return True

    for node in range(n):
        if state[node]==0:
            state[node]=1#给起点染色！！
            if not bfs(node):
                return False
    return True
