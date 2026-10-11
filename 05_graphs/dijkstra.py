import heapq
def dijkstra(graph,start):
    distance={node : float('inf') for node in graph}
    distance[start]=0
    queue=[(0,start)]
    visited=set()
    while queue:
        curr_distance,node =heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        for nei, weight in graph[node]:
            new_distance= weight+ curr_distance
            if new_distance< distance[nei]:
                heapq.heappush(queue,(new_distance,nei))
                distance[nei]= new_distance
    return distance