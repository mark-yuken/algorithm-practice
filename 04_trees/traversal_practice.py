class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def preorder_recursive(root:Node):
    res=[]
    def dfs(node:Node):
        if not node:
            return
        res.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return res
def preorder_iteration_one(root:Node):
    if not root:
        return []
    res=[]
    stack=[root]
    while stack:
        node=stack.pop()
        res.append(node.val)
        if node.right:#为什么这里要和正常顺序相反？因为这里用栈来控制顺序，栈是先进后出（模拟递归用curr主动找方向，所以和正常顺序一样）
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return res
def preorder_iteration_two(root:Node):
    if not root:
        return []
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
    return res
def preorder_iter_three(root:Node):
    if not root:
        return []
    res=[]
    stack=[(root,0)]
    while stack:
        node,state=stack.pop()
        if not node:
            continue
        if state==0:
            res.append(node.val)
            stack.append((node,1))
            stack.append((node.left,0))
        if state==1:
            stack.append((node,2))
            stack.append((node.right,0))
        if state==2:
            pass
    return res
def postorder_iter_two(root:Node):
    if not root:
        return []
    res=[]
    stack=[]
    prev=None
    curr=root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr=curr.left
        curr=stack[-1]
        if not curr.right or curr.right==prev:
            stack.pop()
            res.append(curr.val)
            prev=curr
            curr=None
        else:
            curr=curr.right
    return res