import heapq
def mini_path_sum_in_triangle(triangle:list):
    height=len(triangle)-1
    queue=[(triangle[0][0],0,0)]#[total_sum,index,depth]
    while queue:
        total_sum,index,depth=heapq.heappop(queue)
        if depth==height:
            return total_sum
        heapq.heappush(queue,(total_sum+triangle[depth+1][index],index,depth+1))
        heapq.heappush(queue,(total_sum+triangle[depth+1][index+1],index+1,depth+1))
    return
triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
triangle2=[[-10],[3,2]]
print(mini_path_sum_in_triangle(triangle))