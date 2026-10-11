class Node:
    def __init__(self,val,left,right):
        self.val=val
        self.left=left if left else None
        self.right = right if right else None
def isValid(root):
    if not root:
        return True
    def dfs(node):#不能只判断父子节点的合法性，子节点应该是全局合法的才对
        if not node:
            return True
        flag=False
        if (node.left and node.left.val<node.val) or (node.right and node.right.val>node.val):
            flag=True
        return flag and dfs(node.left) and dfs(node.right)
    return dfs(root)