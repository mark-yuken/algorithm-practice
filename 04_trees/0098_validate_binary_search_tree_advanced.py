class Node:
    def __init__(self,val,left,right):
        self.val=val
        self.left=left if left else None
        self.right = right if right else None
def isValid(root):
    prev=float('-inf')#是recursive中上一个节点的值
    def inorder(node):
        nonlocal prev
        if not node:
            return True
        if not inorder(node.left):
            return False
        if node.val<=prev:
            return False
        prev=node.val#遍历到node节点了，更新值
        return inorder(node.right)
    return inorder(root)