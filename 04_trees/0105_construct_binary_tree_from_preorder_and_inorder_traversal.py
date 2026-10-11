class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def construct(preorder,inorder):
    if not preorder:
        return None
    new_node=Node(preorder[0])
    n=inorder.index(preorder[0])
    new_node.left=construct(preorder[1:n+1],inorder[:n])
    new_node.right=construct(preorder[1+n:],inorder[n+1:])
    return new_node