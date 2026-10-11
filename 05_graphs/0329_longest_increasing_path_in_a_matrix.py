def longest_increasing_path(matrix):
    m,n=len(matrix),len(matrix[0])
    memo=[[0 for i in range(n)] for j in range(m)]#记住以(i,j0为起点时最长的路径是多少(dp)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    def dfs(i,j):
        res=0
        if memo[i][j]!=0:
            return memo[i][j]
        for di,dj in directions:
            if 0<=i+di<m and 0<=j+dj<n and matrix[i+di][j+dj]>matrix[i][j]:
              res=max(res,1+dfs(i+di,j+dj))
        memo[i][j]=res
        return res
    length=1
    for i in range(m):
        for j in range(n):
            length=max(length,dfs(i,j))
    return length
matrix = [[9,9,4],[6,6,8],[2,1,1]]
print(longest_increasing_path(matrix))

