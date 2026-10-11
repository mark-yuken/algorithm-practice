class Node:
    def __init__(self,val,left,right):
        self.val=val
        self.left=left if left else None
        self.right = right if right else None
def IsValid(root):
    def dfs(node,low,high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return dfs(node.left,low,node.val) and dfs(node.right,node.val,high)
    return dfs(root,-2**31,2**31-1)
