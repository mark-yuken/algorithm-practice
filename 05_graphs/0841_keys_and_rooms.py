def cantraversal(rooms):
    length=len(rooms)
    visited=set()
    def dfs(node):
        visited.add(node)
        for nei in rooms[node]:
            if nei in visited:
                continue
            dfs(nei)
    dfs(0)
    if len(visited)!=length:
        return False
    return True

def iteration(rooms):
    length = len(rooms)
    visited = set()
    stack=[(0,0,0)]#(node,state,iter_idx)
    while stack:
        node,state,idx=stack.pop()
        if state==0:
            visited.add(node)
            stack.append((node,1,0))
        if state==1 :
            if idx<len(rooms[node]):
                nei=rooms[node][idx]
                stack.append((node,1,idx+1))#注意，无论如何，两个递归调用之间的所有operation都要倒置
                if nei in visited:#要是这句话在stack.append((node,1,idx+1))的前面，若触发continue，就不会进入idx+1了
                    continue
                stack.append((nei,0,0))
    if len(visited)!=length:
        return False
    return True

