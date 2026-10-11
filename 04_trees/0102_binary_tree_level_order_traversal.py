from collections import deque
class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def level_order(root:Node):
    if not Node:#不在这里判断的话，下面运行到 ……if node.left else None的时候node.left未定义会报错
        return []
    res=[]
    queue=deque([root])
    while queue:
        n=len(queue)
        curr_layer=[]
        for i in range(n):
            node=queue.popleft()
            curr_layer.append(node.val)
            queue.append(node.left) if node.left else None
            queue.append(node.right) if node.right else None
        res.append(curr_layer)
    return res