import heapq
from collections import deque
def cheapest_flight(n,flights,src,dst,k):
    #bulid the adj list
    adj={i:[] for i in range(n)}#{n1:[[n2:money],[]]}
    for edge in flights:
        a,b,price=edge
        adj[a].append([b,price])

    prices={x:float('inf') for x in range(n)}
    prices[src]=0
    steps={x:float('inf') for x in range(n)}#记录每个节点的最短步数
    steps[src]=0
    queue=[(0,src,0)]#(money,node,step)
    while queue:
        curr_money,node,step=heapq.heappop(queue)#贪心
        if node==dst:#到终点了
            return curr_money
        if step>k:
            continue
        if step>=steps[node]:#由于使用了heapq,先弹出来的价格一定小，如果当前的step更多，而且价格更高，直接去除
            continue
        steps[node]=step
        for nei,money in adj[node]:
            heapq.heappush(queue,(curr_money+money,nei,step+1))

    return -1
#用bfs更方便
def flight_bfs(n,flights,src,dst,k):
    adj={x :[] for x in range(n)}#{n1:[[n2:money],[]]}
    for edge in flights:
        n1,n2,weight=edge
        adj[n1].append([n2,weight])
    prices=[float('inf') for i in range(n)]
    prices[src]=0
    counter=0
    queue=deque([(src,0)])
    while queue and counter<k+1:
        n=len(queue)
        for i in range(n):
            node,money=queue.popleft()
            for nei,weight in adj[node]:
                new_money=money+weight
                if new_money<prices[node]:#贪心
                    queue.append((nei,new_money))
        counter+=1
    if prices[dst] < float('inf'):
        return prices[dst]
    return -1