class Node:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
def construct(inorder,postorder):
    if not postorder:
        return None
    node=Node(postorder[-1])
    m=inorder.index(node.val)
    node.left=construct(inorder[:m],postorder[:m])
    node.right=construct(inorder[m+1:],postorder[m:-1])
    return node
def construct_hashtable(inorder,postorder):
    dic={item:index for index,item in enumerate(inorder)}#查询index的时候更快
    def dfs(i_l_ptr,i_r_ptr,p_l_ptr,p_r_ptr):#约定：l_ptr可以取到，r_ptr不能取到
        if p_r_ptr<=p_l_ptr:
            return None
        node=Node(postorder[p_r_ptr-1])
        m=dic[node.val]
        left_size=m-i_l_ptr#下面要用相对偏移，因为m是in order的index
        node.left=dfs(i_l_ptr, m,p_l_ptr,p_l_ptr+left_size)
        node.right=dfs(m+1,i_r_ptr,p_l_ptr+left_size,p_r_ptr-1)
        return node
    return dfs(0,len(inorder),0,len(postorder))#右指针取不到，故向右偏移一位