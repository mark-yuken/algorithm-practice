class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def sustree(root:Node,target):
    res=[]
    def find(node:Node | Node) -> Node | None:
        if not node:
            return# or: return None
        if node.val==target:
            return node
        if target<node.val:
            return find(node.left)
        if target>node.val:
            return find(node.right)
    node=find(root)
    if not node:
        return []
    curr=node
    stack=[]
    while curr or stack:
        while curr:
            res.append(curr.val)
            stack.append(curr)
            curr=curr.left
        curr=stack.pop()
        curr=curr.right
    return res
