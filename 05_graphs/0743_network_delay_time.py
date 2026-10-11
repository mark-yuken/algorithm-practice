import heapq
def max_delay_time(times,n,k):
    #创建邻接表
    adj={i : [] for i in range(1,n+1)}
    for item in times:
        node=item[0]
        adj[node].append(item[1:])
    visited=set()
    distances={x:float('inf') for x in range(1,n+1)}
    distances[k]=0
    #dijkstra
    queue=[(0,k)]
    while queue:
        curr_time, node =heapq.heappop(queue)#不用反转值，这题是求最优路径的不同节点的最长时间
        if node in visited:
            continue
        visited.add(node)
        for nei_relation in adj[node]:
            nei=nei_relation[0]
            new_time=curr_time+nei_relation[1]
            if new_time<distances[nei]:
                distances[nei]=new_time
                heapq.heappush(queue,(new_time,nei))

    if len(visited)!=n:
        return -1
    return max(distances.values())

