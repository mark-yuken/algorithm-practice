class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def kth_smallest(root:Node,k):
    res=None
    counter=0
    def dfs(node:Node):
        nonlocal counter,res
        if not node:
            return
        dfs(node.left)
        counter += 1#是中序遍历，对当前node的操作必须要在中间
        if counter==k:
            res=node.val
        dfs(node.right)
        return
    dfs(root)
    return res
