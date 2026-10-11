class Node:
    def __init__(self, val, neighbour=None):
        self.val = val
        self.neighbour = neighbour if neighbour else []
def cloneGraph(startNode):
    if not startNode:
        return None
    visited={}#用于建立从原节点到新节点到映射，来储存和访问（通过旧节点）新节点
    def dfs(node):
        if node in visited:
            return
        clonedNode=Node(node.val)
        visited[node]=clonedNode
        for nei in node.neighbour:
            dfs(nei)
            clonedNode.neighbour.append(visited[nei])
        return
    dfs(startNode)
    return visited[startNode]

def clone_graph_iter(start_node:Node):
    visited={}
    stack=[(start_node,0,0)]
    while stack:
        node,state,iterorder=stack.pop()
        if state==0:
            if node in visited:
                continue
            clonedNode = Node(node.val)
            visited[node] = clonedNode
            stack.append((node,1,0))
        if state==1:
            n = len(node.neighbour)
            nei=node.neighbour[iterorder]
            if iterorder>=n:
                continue
            stack.append((node,1,iterorder+1))
            stack.append((nei,0,0))
            visited[node].neighbour.append(visited[nei])
    return visited[start_node]
#这里循环难点在于dfs之后还有操作（非递归），不方便进行。我们直接把它变成一个递归，这样dfs/after/next_loop三个就可以反向压栈了
#终极大招
def clone_graph_iter_best(start_node: Node):
    if not start_node:
        return None
    visited = {}
    stack = [(start_node, 0, 0)]
    while stack:
        node, state, iterorder = stack.pop()
        n = len(node.neighbors)
        if state == 0:
            if node in visited:
                continue
            visited[node] = Node(node.val)  # 克隆节点
            stack.append((node, 1, 0))  # 进入循环状态
        elif state == 1:  # 循环入口
            if iterorder >= n:
                continue
            neighbor = node.neighbors[iterorder]
            stack.append((node, 1, iterorder + 1))  # 继续下一个neighbor
            stack.append((node, 2, iterorder))  # ← 回来接边 (state=2)
            stack.append((neighbor, 0, 0))  # 先递归克隆neighbor
        elif state == 2:  # neighbor已克隆，现在接边
            neighbor = node.neighbors[iterorder]
            visited[node].neighbors.append(visited[neighbor])
    return visited[start_node]

node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node1.neighbour = [node2, node4]
node2.neighbour = [node1, node3]
node3.neighbour = [node2, node4]
node4.neighbour = [node3, node1]
print(cloneGraph(node1).neighbour)