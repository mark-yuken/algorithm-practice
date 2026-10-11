class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def path(root:Node):
    res=[]
    if not root:
        return res
    def dfs(node,path):
        path+=f'{node.val}'
        if not node.left and not node.right:
            res.append(path[:])
            return
        if node.left:
            dfs(node.left,path)
        if node.right:
            dfs(node.right,path)
    dfs(root,"")
    return res