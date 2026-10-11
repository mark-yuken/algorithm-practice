class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def pathSum(root,targetSum):
    res=[]
    def dfs(node,path,curr_sum):
        if not node:
            return
        if not node.left and not node.right:
            if curr_sum==targetSum:
                res.append(path[:])
            return

        dfs(node.left,path+[node.left.val],curr_sum+node.left.val) if node.left else None#其实非常不优雅，应该让每个子节点管好自己的事，在dfs下面的children之前处理自己
        dfs(node.right,path+[node.right.val],curr_sum+node.right.val) if node.right else None

        return
    dfs(root,[root.val],root.val) if root else None
    return res