class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def inorder(root):#递归版本
    res=[]
    def traversal(node):
        if not node:
            return
        traversal(node.left)
        res.append(node.val)
        traversal(node.right)
        return
    traversal(root)
    return res
def inorder_iter(root):
    res=[]
    stack=[]
    curr=root
    while curr or stack:
        while curr:
            stack.append(curr.val)
            curr=curr.left
        curr=stack.pop()
        res.append(curr.val)
        curr=curr.right

    return res
