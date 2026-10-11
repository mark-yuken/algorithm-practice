class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def robbery(root:Node):#会有很多重复计算
    def dfs(node:Node,status:int):#status0: don't steal
        if node==None:
            return 0
        if status==0:
            left_val=max(dfs(node.left,1),dfs(node.left,0))
            right_val=max(dfs(node.right,1),dfs(node.right,0))
            return left_val+right_val
        if status==1:
            left_val=dfs(node.left,0)
            right_val=dfs(node.right,0)
            return left_val+node.val+right_val
    return max(dfs(root,0),dfs(root,1))
def dp(root:Node):#选或不选都同时返回
    def dfs(node:Node):#return (x:when selected,y:when not selected)
        if not node:
            return (0,0)
        l_x,l_y=dfs(node.left)
        r_x,r_y=dfs(node.right)
        x=l_x+node.val+l_y
        y=max(l_x,l_y)+max(r_x,r_y)
        return (x,y)
    res=dfs(root)
    return max(res[0],res[1])
