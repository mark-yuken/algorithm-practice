class Node:
    def __init__(self, val, neighbour=None):
        self.val = val
        self.neighbour = neighbour if neighbour else None
def clone(startNode):
    newStart=Node(startNode.val)
    visited=set()
    def dfs(node):
        if node in visited:
            return
        newNode = Node(node.val)
        visited.add(node)
        for nei in node.neighbour:



            dfs(nei)

        return
    dfs(startNode)
    return newStart
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node1.neighbors = [node2, node4]
node2.neighbors = [node1, node3]
node3.neighbors = [node2, node4]
node4.neighbors = [node3, node1]
