class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def lowest_common(root:Node,p:Node,q:Node):
    def find(node:Node):#这个函数承担2个功能，1是找二者中的任意一个节点，2是返回ancestor
        if not Node:
            return None
        if q==node or p==node:
            return node
        left=find(node.left)
        right=find(node.right)
        if left and right:#在此分叉了
            return node
        return left or right
    return find(root)
def lowest_common_iter(root:Node,p:Node,q:Node):
    rev=None
    stack=[(root,None,0)]
    while stack:
        node,return_val,state=stack.pop()
        if state==0:
            if not node:
                rev=None
                continue
            if q == node or p == node:
                rev=node
                continue
            stack.append((node,rev,1))
            stack.append((node.left,None,0))
        if state==1:
            stack.append((node,rev,2))
            stack.append((node.right,None,0))
        if state==2:
            if return_val and rev:
                rev=node
                continue
            rev= return_val or rev
            continue
    return rev
