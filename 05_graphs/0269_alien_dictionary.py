from collections import deque
def order(words):
    res=[]
    indegree={x:0 for word in words for x in word}
    n=len(words)
    adj={x:set() for word in words for x in word}#用列表会导致重复加入，致使后者的入度始终无法减到0
    def find_differ(s1,s2):
        for i in range(min(len(s1),len(s2))):
            if s1[i]!=s2[i]:
                return s1[i],s2[i]

    for i in range(n-1):
        if len(words[i])>len(words[i+1]) and words[i][:len(words[i+1])]==words[i+1]:#前缀倒置，错误
            return False
        s1,s2=find_differ(words[i],words[i+1])
        indegree[s2]+=1
        adj[s1].add(s2)
    queue= deque([x for x in indegree if indegree[x]==0])

    while queue:
        curr=queue.popleft()
        res.append(curr)
        for nei in adj[curr]:
            indegree[nei]-=1
            if indegree[nei]==1:
                queue.append(nei)
    if len(res)!=len(indegree):
        return False
    return ''.join(res)