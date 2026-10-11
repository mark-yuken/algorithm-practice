class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

def make_a_fortune(root:Node):
    max_sum=float('-inf')
    def dfs(node:Node,choosed):
        nonlocal max_sum
        if not node:
            return 0
        if choosed:
            left=dfs(node.left,False)
            right=dfs(node.right,False)
            max_sum=max(node.val+left+right,max_sum)
            return max(node.val+left,node.val+right)
        else:
            left=max(dfs(node.left,True),dfs(node.left,False))
            right=max(dfs(node.right,True),dfs(node.right,False))
            max_sum = max(node.val + left + right, max_sum)
            return max(left,right)
    dfs(root,True)
    dfs(root,False)
    return max_sum
def make_a_fortune_efficiently(root:Node):
    def dfs(node:Node):#这里不需要全局变量，这道题目里面，小偷是可以分叉走的，直接返回左右总和即可
        if not node:
            return 0,0
        left_choosed,left_skipped=dfs(node.left)#让dfs()一次性返回两个值，复杂度是o(n),刚刚返回一个值，是o(2^n)
        right_choosed,right_skipped=dfs(node.right)
        curr_choosed=node.val+left_skipped+right_skipped
        curr_skipped=max(left_skipped,left_choosed) + max(right_skipped,right_choosed)
        return curr_choosed,curr_skipped
    return max(dfs(root))