from collections import defaultdict
def nonexsist(n,graph):
    Adjlist=defaultdict(list)#to construct the adjancent list
    for item in graph:
        Adjlist[item[1]].append(item[0])
    state=[0 for i in range(n)]#0为未访问过，1为访问中，2为访问过确认安全了,3为访问确认过错误了
    def dfs(node):

        if state[node]==2:
            return True
        if state[node]==1:
            #state[node]=3   不需要第四色，因为一旦发现false，就会终止dfs，并且让主函数立即返回False
            return False
        #if state[node]==3:
            return False
        for nei in Adjlist[node]:
            state[node]=1
            if not dfs(nei):
                #state[node] = 3
                return False

        state[node]=2
        return True
    for item in graph:
        if not dfs(item[1]):
            return False
    return True
graph=[[1, 0], [2, 1], [0,2]]
print(nonexsist(3,graph))