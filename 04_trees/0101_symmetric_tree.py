class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def is_symmetric(root:Node):
    def dfs(n1,n2):
        if not n1 and not n2:
            return True
        if not n1 or not n2:
            return False
        if n1!=n2 :
            return False
        return dfs(n1.left,n2.right) and dfs(n1.right,n2.left)
    if not root:
        return True
    return dfs(root.left,root.right)
def is_symmetric_iter(root:Node):
    res=True
    stack=[(root.left,root.right,0)]
    while stack:
        n1,n2,state=stack.pop()
        if state==0:
            if not n1 and not n2:
                res= True
                continue
            if not n1 or not n2:
                res= False
                continue
            if n1 != n2:
                res= False
                continue
            stack.append((n1,n2,1))
            stack.append((n1.left,n2.right,0))
        elif state==1:
            if not res:
                continue
            stack.append((n1,n2,2))
            stack.append((n1.right,n2.left,0))
        elif state==2:
            pass
    return res
def is_symmetric_iter_two(root:Node):
    res=True
    stack=[(root.left,root.right,0)]
    while stack:
        n1,n2,state=stack.pop()
        if state==0:
            if not n1 and not n2:
                res= True
                continue
            if not n1 or not n2:
                res= False
                continue
            if n1 != n2:
                res= False
                continue
            stack.append((n1,n2,1))

        elif state==1:
            if not res:
                continue
            stack.append((n1,n2,2))
            stack.append((n1.left, n2.right, 0))

        elif state==2:
            stack.append((n1.right, n2.left, 0))
            pass
    return res
from collections import deque
def symmetry_tree_bfs(root:Node):
    if not root:
        return True
    queue=deque([root.left,root.right])
    while queue:
        n1=queue.popleft()
        n2=queue.popleft()
        if not n1 and not n2:
            pass
        elif not n1 and n2:
            return False
        elif n1 and not n2:
            return False
        elif n1.val!=n2.val:
            return False
        queue.append(n1.left)
        queue.append(n2.right)
        queue.append(n1.right)
        queue.append(n2.left)
    return True