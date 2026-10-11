import heapq
def min_path_sum(grid:list[list[int]]):
    m,n=len(grid),len(grid[0])
    queue=[(grid[0][0],0,0)]#(i,j,total-cost)
    def isvalid(i,j):
        if 0<=i<m and 0<=j<n:
            return True
        return False
    while queue:
        curr_cost,i,j=heapq.heappop(queue)
        if i==m-1 and j==n-1:
            return curr_cost
        if isvalid(i+1,j):
            heapq.heappush(queue,(curr_cost+grid[i+1][j],i+1,j))
        if isvalid(i,j+1):
            heapq.heappush(queue,(curr_cost+grid[i][j+1],i,j+1))
    return '!'
grid=[[1,2,3],[4,5,6]]
print(min_path_sum(grid))
