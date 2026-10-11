class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def diameter(root:Node):#这个版本太繁琐了
    d=0
    def dfs(node:Node,counter):
        nonlocal d
        if node:
            counter+=1
        if not node:
            return counter
        left=dfs(node.left,counter)
        right=dfs(node.right,counter)
        d=max(d,left+right-2*counter)
        return max(left,right)
    dfs(root,0)
    return d
def diameter_advanced(root: Node):
    d = 0
    def dfs(node):
        nonlocal d
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        d = max(d, left + right)
        return max(left, right) + 1
    dfs(root)
    return d