class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def pathSum(root,targetSum):
    res=[]
    def dfs(node,path,sum):
        if not node :#终止条件不对，应该在Leaf处终止；错误的方法会多添加一个path
            if sum==targetSum:
                res.append(path[:])
            return
        path+=[node.val]
        sum+=node.val
        dfs(node.left,path,sum)
        dfs(node.right,path,sum)
        path.pop()
        sum-=node.val#sum不用回溯
        return
    dfs(root,[],0)
    return res