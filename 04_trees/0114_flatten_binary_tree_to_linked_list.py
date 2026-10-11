class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def faltten(root:Node):
    if not root:
        return None
    def dfs(node:Node):
        if not node:
            return None
        if not node.left and not node.right:
            return node
        left=dfs(node.left)
        right=dfs(node.right)
        temp=node.right
        if left:
            node.right=node.left
            node.left=None
            left.right=temp
            #return right
        if right:
            return right
        if left :return left
        return node
    dfs(root)
    return root