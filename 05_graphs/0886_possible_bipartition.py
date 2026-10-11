from collections import deque
def bipartition(n,dislikes):
    state=[0 for i in range(n)]
    adj={x:[] for x in range(n)}
    for edge in dislikes:
        a,b=edge
        adj[a].append(b)

    def bfs(node):
        queue=deque([(node,1)])
        while queue:
            curr,color=queue.popleft()
            for nei in adj[curr]:
                if state[nei]==color:
                    return False
                if state[nei]==0:
                    state[nei]=2 if color==1 else 1
                    queue.append((nei,state[nei]))
        return True
    for i in range(n):
        if not state[i]:
            state[i]=1
            if not bfs(i):
                return False
    return True
