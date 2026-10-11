import heapq
def path(n,edges,succProb,start,end):
    #创建无向图
    adj={c:[] for c in range(n)}#{node:[[nei1,prob1],[nei2,prob2]]}
    for idx in range(len(edges)):
        edge=edges[idx]
        u,v=edge
        adj[u].append([v,succProb[idx]])
        adj[v].append([u,succProb[idx]])

    prob={i : 0 for i in range(n)}
    prob[start]=1
    visited=set()
    queue=[(1,start)]
    while queue:
        curr_prob,node=heapq.heappop(queue)#需要pop最大概率，里面的元素要反转
        curr_prob*=-1
        if node in visited:
            continue
        visited.add(node)
        for relation in adj[node]:
            nei,proba=relation
            new_prob=curr_prob*proba
            if new_prob>prob[nei]:
                prob[nei]=new_prob
                heapq.heappush(queue,(-new_prob,nei))

    if end not in visited:
        return 0
    return prob[end]

