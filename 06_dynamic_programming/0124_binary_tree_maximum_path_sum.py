class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def tree(root:Node):
    res=-float('inf')
    def dfs(node:Node):
        nonlocal res
        if node==None:
            return 0
        left_sum=max(dfs(node.left),0)#当一边是负的，我们完全可以不取
        right_sum=max(dfs(node.right),0)
        res=max(res,left_sum+node.val+right_sum)
        return max(left_sum+node.val,right_sum+node.val)
    dfs(root)
    return res