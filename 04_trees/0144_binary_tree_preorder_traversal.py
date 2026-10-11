class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def preorder(root):
    res=[]
    def dfs(node):
        if not node:
            return
        res.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return res
def preorder_iter(root):
    res=[]
    stack=[]
    curr=root
    while curr or stack:
        while curr:
            res.append(curr.val)
            stack.append(curr)
            curr=curr.left
        curr=stack.pop()
        curr=curr.right
