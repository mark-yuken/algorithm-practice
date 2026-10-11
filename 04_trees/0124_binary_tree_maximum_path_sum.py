class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def max_sum(root:Node):
    res=float('-inf')
    def dfs(node:Node):
        nonlocal res
        if not node:
            return 0
        left=max(0,dfs(node.left))#如果有一个子树是小于0的，就不要把它包含到path中
        right=max(0,dfs(node.right))
        temp=left + right +node.val#更新的是两边路径的和
        res=max(res,temp)
        return max(left,right)+node.val#返回的是最大的路径
    dfs(root)
    return res
