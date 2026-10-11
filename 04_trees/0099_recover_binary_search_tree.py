class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def recovery(root):#使用中序遍历法；这里就是找逆序：一次交换会产生1或2个逆序。定位逆序即可
    firstnode=None
    secondnode=None
    prevnode=None
    def dfs(node):
        nonlocal firstnode,secondnode,prevnode
        if not node:
            return
        dfs(node.left)
        if prevnode and prevnode.val>=node.val:
            if not firstnode:
                firstnode=prevnode
                secondnode=node
            else:
                secondnode=node#是后面一个
        prevnode=node
        dfs(node.right)
    dfs(root)
    firstnode.val,secondnode.val=secondnode.val,firstnode.val#在dfs(root)之后交换
    return