def min_cost(points):
    n=len(points)
    costs=0
    min_distance=[float('inf') for i in range(n)]
    min_distance[0]=0
    visited=set()
    counter=0
    def mht_dis(n1,n2):
        x1,y1=points[n1]
        x2,y2=points[n2]
        return abs(x1-x2)+abs(y1-y2)

    while counter<n:
        idx=-1
        smallest=float('inf')
        for i in range(n):#找到那个距离已连通区域最近的node
            if (i not in visited) and min_distance[i]<smallest:
                idx=i
                smallest=min_distance[i]
        #加入联通区
        visited.add(idx)
        counter+=1
        min_distance[idx]=0
        costs+=smallest
        #更新其他点到连通区的距离
        for i in range(n):
            if i not in visited and min_distance[i]>mht_dis(i,idx):
                min_distance[i]=mht_dis(i,idx)

    return costs