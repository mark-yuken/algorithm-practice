class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def postorder(root):
    res=[]
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        dfs(node.right)
        res.append(node.val)
    dfs(root)
    return res
def postorder_iter(root):
    res=[]
    stack=[]
    curr=root
    prev=None
    while curr or stack:
        while curr:
            stack.append(curr)
            curr=curr.left
        curr=stack[-1]
        if not curr.right or curr.right==prev:#必须右子树不存在或者已经被遍历完了才能加入root
            stack.pop()
            res.append(curr.val)
            prev=curr
            curr=None#跳过下一个循环中向左走的那个loop
        else:
            curr=curr.right#右子树存在或者没走过的，就要遍历右子树了
    return res
def postorder_iter_stack_simulator(root:Node):
    res=[]
    stack=[(root,0)]
    while stack:
        node,state=stack.pop()
        if state==0:
            if not node:
                continue
            stack.append((node,1))
            stack.append((node.left,0))
        if state==1:
            stack.append((node,2))
            stack.append((node.right,0))
        if state==2:
            res.append(node.val)
    return res
