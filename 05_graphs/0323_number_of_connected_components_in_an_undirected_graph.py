from collections import deque
def number(edges,n):
    res=0
    visited=[False for _ in range(n)]
    adj={c:[] for c in range(n)}
    for edge in edges:
        adj[edge[0]].append(edge[1])
        adj[edge[1]].append(edge[0])

    def bfs(node):
        visited[node] = True
        queue=deque([node])
        while queue:
            curr=queue.popleft()
            for nei in adj[curr]:
                if not visited[nei]:
                    visited[nei] = True
                    queue.append(nei)

    for node in range(n):
        if not visited[node]:
            res+=1
            bfs(node)
    return res

def number_union_find(edges,n):
    #一开始全部不连通，每个人的parent都是自己
    counter=n
    parent={c:c for c in range(n)}#parent[i]是i的上级(不一定是最上级)
    def find(node):
        if node==parent[node]:
            return node
        parent[node]=find(parent[node])#path compression
        return parent[node]
    #有边相连的改变其中一个的parent
    for edge in edges:
        root1=find(edge[0])
        root2=find(edge[1])
        if root1!=root2:
            parent[root1]=root2#把这两个分支的老大设为同一个
            #不连通的分量减1
            counter-=1
    return counter