def path(tickets:list):#tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
    #n=len(tickets)
    adj={i:[] for i in tickets}
    for edge in tickets:
        u,v=edge
        adj[u].append(v)
    for node in adj.keys():
        adj[node].sort(reverse=True)
    res=[]
    def dfs(node):
        while adj[node]:
            next=adj[node].pop()
            dfs(next)
        res.append(node)
    dfs("JFK")
    return res[::-1]