import heapq
#union find
def cost(n,connections:list):
    parent=[i for i in range(1,n+1)]
    connections.sort(key=lambda x:x[2])
    cost=0
    counter=0
    def find(node):
        if node==parent[node]:
            return node
        parent[node]=find(parent[node])
        return parent[node]
    def union(n1,n2):
        root1=find(n1)
        root2=find(n2)
        parent[root1]=root2
    for edge in connections:
        node1,node2,weight=edge
        if find(node1)!=find(node2):
            union(node1,node2)
            cost+=weight
            counter+=1#每次合并一个edge，就记一次
    if counter!=n-1:
        return -1
    return cost
#prim
def cost_(n,connections):
    adj={i:[] for i in range(1,n+1)}
    for edge in connections:
        u,v,weight=edge
        adj[u].append([v,weight])
        adj[v].append([u,weight])
    visited=set()
    total_cost=0
    queue=[(1,0)]#(node,cost),cost是每条边上的权重
    while queue:
        node,cost=heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        total_cost+=cost
        if len(visited)==n:
            return total_cost
        for nei,weight in adj[node]:
            if nei not in visited:
                heapq.heappush(queue,(nei,weight))
    return -1