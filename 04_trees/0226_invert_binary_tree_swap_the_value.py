from collections import deque
class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def invert(root:Node):
    if not root:
        return root
    queue=deque([root])
    while queue:
        n=len(queue)
        for i in range(n//2):
            queue[i].val,queue[n-1-i].val=queue[n-1-i].val,queue[i].val
        node=queue.popleft()
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return root