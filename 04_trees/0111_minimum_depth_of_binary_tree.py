from collections import deque
class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def min_depth(root:Node):
    if not root:
        return 0
    def dfs(node:Node,depth):
        if node:
            depth+=1
        if not node:
            return float('inf')
        if not node.left and not node.right:
            return depth
        left=dfs(node.left,depth)
        right=dfs(node.right,depth)
        return min(left,right)
    return dfs(root,0)
def min_depth_bfs(root:Node):
    if not root:
        return 0
    queue=deque([root])
    depth=0
    while queue:
        n=len(queue)
        depth+=1
        for i in range(n):
            node=queue.popleft()
            if not node.left and not node.right:
                return depth
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return depth