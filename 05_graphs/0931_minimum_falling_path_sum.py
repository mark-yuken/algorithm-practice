import heapq
def min_falling_path_sum(matrix):
    n=len(matrix)
    queue=[]
    for i in range(n):
        queue.append((matrix[0][i],0,i))
    steps=[(1,-1),(1,0),(1,1)]
    def isvalid(i,j):
        if 0<=i<n and 0<=j<n:
            return True
        return False
    while queue:
        curr_cost,i,j=heapq.heappop(queue)
        if i==n-1:
            return curr_cost
        for di,dj in steps:
            if isvalid(i+di,j+dj):
                heapq.heappush(queue,(curr_cost+matrix[i+di][j+dj],i+di,j+dj))
    return '!'
matrix=[[-19,57],[-40,-5]]
print(min_falling_path_sum(matrix))

