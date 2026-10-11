from collections import deque
class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def invert(root:Node):
    def dfs(node:Node):
        if not node:
            return
        node.left,node.right=node.right,node.left
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return root
def invert_iter(root:Node):
    stack=[]
    curr=root
    while curr or stack:
        while curr:
            curr.left, curr.right = curr.right, curr.left
            stack.append(curr)
            curr=curr.left
        curr=stack.pop()
        curr=curr.right
    return root
def invert_iter_advanced(root:Node):
    stack=[(root,0)]
    while stack:
        node,state=stack.pop()
        if not node:
            continue
        if state==0:
            node.left, node.right = node.right, node.left
            stack.append((node,1))
            stack.append((node.left,0))
        if state==1:
            stack.append((node,2))
            stack.append((node.right,0))
        if state==2:
            pass
    return root
def recursive(node):
    recursive(node.left)
    #an operation
    recursive(node.right)
    #another operation
    recursive(node.back)