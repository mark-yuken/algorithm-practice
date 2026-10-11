def findReduntantConnection(edges):
    L=len(edges)
    parent=[ i for i in range(L+1)]
    def find_root(node):
        if parent[node]==node:
            return node
        parent[node]=find_root(node)#路径压缩
        return parent[node]
    for a,b in edges:
        root_a=find_root(a)
        root_b=find_root(b)
        if root_a==root_b:
            return [a,b]
        parent[root_a]=root_b
    return []