class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def pathsum(root:Node,target):
    def dfs(node,pathsum):
        pathsum+=node.val
        if pathsum>target:
            return False
        if not node.left and not node.right:
            if pathsum==target:
                return True
            return False
        left=dfs(node.left,pathsum) if node.left else False
        right=dfs(node.right,pathsum) if node.right else False
        return right or left
    if not root:
        return False
    return dfs(root,0)