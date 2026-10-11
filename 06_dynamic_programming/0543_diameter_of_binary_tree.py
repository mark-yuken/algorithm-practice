class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left = left
        self.right = right

def diameter(root:Node):
    res=0
    def dfs(node:Node):
        nonlocal res
        if not node:
            return 0
        if not node.left and not node.right:
            return 0
        left_len=dfs(node.left)
        right_len=dfs(node.right)
        res=max(res,left_len+right_len+(node.left is not None)+(node.right is not None))
        return max(left_len,right_len)+1
    dfs(root)
    return res