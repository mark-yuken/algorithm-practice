class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def isbalanced(root:Node):
    if not root:
        return True
    def dfs(node:Node):
        if not node:
            return 0
        left_depth=dfs(node.left)
        if left_depth==-1:
            return -1
        right_depth=dfs(node.right)
        if right_depth==-1:
            return -1
        if abs(left_depth-right_depth)>1:
            return -1
        return max(left_depth,right_depth)+1
    return dfs(root)!=-1
def iteration(root:Node):
    stack=[(root,0,0)]#(node,return_value,state)
    return_num=0
    while stack:
        node,dilivery,state=stack.pop()
        if state==0:
            if not node:
                continue
            stack.append((node,0,1))
            stack.append((node.left,0,0))
        elif state==1:
            leftdepth=return_num
            if leftdepth==-1:
                return_num=-1
                continue
            stack.append((node,leftdepth,2))
            stack.append((node.right,0,0))
        elif state==2:
            rightdepth=return_num
            if rightdepth==-1:
                return_num=-1
                continue
            leftdepth=dilivery
            if abs(leftdepth - rightdepth) > 1:
                return_num=-1
                continue
            return_num=max(leftdepth, rightdepth) + 1
    return return_num!=-1













def isbanlance_iter(root:Node):
    depth=0#凡事递归函数有返回值的都要在外面建立一个全局变量来储存
    stack=[(root,0,0)]
    while stack:
        node,height,state=stack.pop()
        if state==0:
            if not node:
                depth=0
                continue
            stack.append((node,height,1))
        elif state==1:
            stack.append((node,height, 2))
            stack.append((node.left,0,0))
        elif state==2:
            if depth==-1:
                continue
            stack.append((node,depth,3))#把已经算好的depth（left的深度）存起来，防止下面被right的递归调用覆盖
            stack.append((node.right,0,0))#每一个状态都必须以压栈结尾
        elif state==3:
            if depth==-1:
                continue
            if abs(height-depth)>1:
                depth=-1
                continue
            depth=max(height,depth)+1
    return depth!=-1
