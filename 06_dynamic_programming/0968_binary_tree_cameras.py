class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def camera(root:Node):#贪心方法失误
    def dfs(node:Node):
        if not node:
            return 0,False,True
        if not node.left and not node.right:
            return 0,False,False
        left_num,l_place,l_monitored=dfs(node.left)
        right_num,r_place,r_monitored=dfs(node.right)
        #放monitor
        if l_monitored and r_monitored and (not(l_place or r_place))or((not l_monitored) or (not r_monitored)):
            return left_num+right_num+1,True,True
        #不放monitor
        return left_num+right_num,False,l_place or r_place
    res,_,_=dfs(root)
    return res
def camera_right(root:Node):
    res=0
    def dfs(node:Node):#当前节点0:not monitored，1:place a monitor,2:monitored
        nonlocal res
        if not node:
            return 2
        l_status,r_status=dfs(node.left),dfs(node.right)
        if l_status==0 or r_status==0:
            res+=1
            return 1
        if l_status==1 or r_status==1:
            return 2
        return 0
    if dfs(root)==0:#最顶部节点特殊情况
        res+=1
    return res
