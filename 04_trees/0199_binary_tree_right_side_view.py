from collections import deque
class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def view_bfs(root:Node):
    if not root:
        return None
    queue=deque([root])
    res=[]
    while queue:
        n=len(queue)
        last=None
        for i in range(n):
            node=queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            if i==n-1:
                last=node
        res.append(last.val)
    return res
def view_dfs(root:Node):#先往右走，再往左走
    res=[]
    def dfs(node:Node,depth):
        if not node:
            return
        if depth>len(res):#如果这一层没来过，加入！
            res.append(node.val)
        dfs(node.right,depth+1)
        dfs(node.left,depth+1)
    dfs(root,1)
    return res

