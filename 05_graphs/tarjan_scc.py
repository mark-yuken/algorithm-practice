def tarjan(n:int,edges:list[list[int]]):
    adj={i:[] for i in range(n)}
    for u,v in edges:
        adj[u].append(v)
    stack=set()
    dfn=[-1 for i in range(n)]
    low=[-1 for i in range(n)]
    scc=[]
    timer=0
    def dfs(node):
        nonlocal timer
        dfn[node],low[node]=timer
        timer+=1
        stack.add(node)
        for nei in adj[node]:
            if dfn[nei]==-1:
                dfs(nei)
                low[node]=min(low[node],low[nei])
            elif nei in stack:
                low[node]=min(low[node],dfn[nei])#找到环了，用邻居的祖宗来更新自己的low
        if dfn[node]==low[node]:
            curr_scc=[]
            while True:
                curr=stack.pop()
                curr_scc.append(curr)
                if curr==node:
                    break
            scc.append(curr_scc)
    for node in range(n):
        if dfn[node]==-1:
            dfs(node)
    return scc

