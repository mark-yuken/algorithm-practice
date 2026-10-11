class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def delete(root:Node,key):#Wrong
    def dfs(node:Node):
        if not node:
            return
        if node.val==key:
            if not node.right:
                node=node.left#node是局部变量，直接赋值不会影响到原树
                return
            if not node.left:
                node=node.right
                return
            curr=node.right
            if not curr.left:
                node=node.right
                return
            while curr.left.left:
                curr=curr.left
            node.val=curr.left.val
            curr.left=None#不能直接把替补删除，因为它有可能还有右子树呢，只能继续递归删除
            return
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return root
def delete_(root:Node,key):
    def dfs(node:Node,target):#执行删除操作，并返回操作之后应在原来这个node位置上的node
        if not node:
            return None
        if node.val==target:
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            curr=node.right
            while curr.left:
                curr=curr.left
            node.val=curr.val
            node.right=dfs(node.right,curr.val)#去删除替补者
            return node
        if target<node.val:
            node.left=dfs(node.left,target)
            return node
        else:
            node.right=dfs(node.right,target)
            return node
    root=dfs(root,key)#root也可能被删
    return root

