def findbridges(n:int,connections:list[list[int]]):
    adj={i:[] for i in range(n)}
    for edge in connections:
        u,v=edge
        adj[u].append(v)
        adj[v].append(u)
    disc=[-1 for i in range(n)]
    low=[-1 for i in range(n)]
    bridges=[]
    timer=0
    def dfs(node,parent):
        nonlocal timer
        disc[node]=low[node]=timer
        for nei in adj[node]:
            if nei ==parent:
                continue
            if disc[nei]==-1:
                dfs(nei,node)
                low[node]=min(low[node],low[nei])
                if low[nei] > disc[node]:
                    bridges.append([node,nei])
            else:
                low[node]=min(low[node],disc[nei])
    for node in range(n):
        if disc[node]==-1:
            dfs(node,-1)
    return bridges




