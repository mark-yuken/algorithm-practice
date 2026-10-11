class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def common(root:Node,p:Node,q:Node):#利用搜索树的排序性质
    small,big=min(p.val,q.val),max(p.val,q.val)
    def dfs(node:Node):
        if small<=node.val and big>=node.val:#如果node被夹在中间：that's it!
            return node
        elif big<node.val:#都在左边，就找左子树
            return dfs(node.left)
        elif small>node.val:#都在右边，就找右子树
            return dfs(node.right)
    return dfs(root)