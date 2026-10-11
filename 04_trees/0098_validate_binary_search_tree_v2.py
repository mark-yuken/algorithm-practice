class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def isvalid(root:Node):
    if not root:
        return True
    prev=-2**31
    def bfs(node:Node):
        nonlocal prev
        if not node:
            return True
        if not bfs(node.left):
            return False
        if prev>=node.val:
            return False
        prev=node.val
        return bfs(node.right)
    return bfs(root)