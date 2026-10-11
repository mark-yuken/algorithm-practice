from collections import deque
class Node:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next if next else []
def can_schedule(numCourses, prerequisites ):#Node类冗余，应改为adjacent list,并使用3色标记
    nodes={}
    safe=[False]*numCourses
    for i in range(numCourses):
        nodes[i]=Node(i)
    for item in prerequisites:
        node=nodes[item[1]]
        node.next.append(nodes[item[0]])
    def dfs(node,path:set):
        if safe[node.val]:
            return True
        if node in path:
            return False
        for n in node.next:
            path.add(n)
            if not dfs(n,path):
                return False
            path.remove(n)
        safe[node.val]=True
        return True
    for i in range(numCourses):
        if safe[i]:
            continue
        if not dfs(nodes[i],set()):
            return False
    return True
def can_schedule_(numCourses, prerequisites):#使用adjacent list
    #construct adjacent list
    adjacent={}
    for i in range(numCourses):
        adjacent[i]=[]
    for item in prerequisites:
        adjacent[item[1]].append(item[0])
    #标记数组
    state=[0]*numCourses  #0:haven't visited 1:being visited 2:have been visited & is safe
    def dfs(n):
        if state[n]==2:
            return True
        if state[n]==1:
            return False
        if state[n]==0:
            state[n]=1
            for nei in adjacent[n]:
                if not dfs(nei):
                    return False
            state[n]=2
            return True
    #tarverse all the node
    for i in range(numCourses):
        if not dfs(i):
            return False
    return True
def schedule(numCourses, prerequisites):#返回课表
    order=[]
    # construct adjacent list
    adjacent = {}
    for i in range(numCourses):
        adjacent[i] = []
    for item in prerequisites:
        adjacent[item[1]].append(item[0])
    # 标记数组
    state = [0] * numCourses  # 0:haven't visited 1:being visited 2:have been visited & is safe
    def dfs(n):
        if state[n] == 2:
            return True
        if state[n] == 1:
            return False
        if state[n] == 0:
            state[n] = 1
            for nei in adjacent[n]:
                if not dfs(nei):
                    return False
            state[n] = 2
            order.append(n)
            return True
    # tarverse all the node
    for i in range(numCourses):
        if not dfs(i):
            return False
    return order[::-1]#递归是从最底部开始返回的，因此要反转order
def schedule_bfs(numCourses, prerequisites):#如果能完成规划，则输出课表；否则输出False
    res=[]
    adj={x:[] for x in range(numCourses)}
    #计算入度和创建邻接表
    indegree=[0 for i in range(numCourses)]
    for item in prerequisites:
        indegree[item[0]]+=1
        adj[item[1]].append(item[0])

    queue=deque([])
    for i in range(numCourses):
        if indegree[i]==0:
            queue.append(i)
    #bfs
    while queue:
        curr=queue.popleft()
        res.append(curr)
        for nei in adj[curr]:
            indegree[nei]-=1
            if indegree[nei]==0:
                queue.append(nei)
    if len(res)!=numCourses:
        return False
    return res
