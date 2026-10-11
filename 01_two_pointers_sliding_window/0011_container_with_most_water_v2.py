def container(height:list[int]):
    left=0
    res=0
    for right in range(1,len(height)):
        h=height[right]
        while height[left]<h:
            left+=1
        res = max(res, min(height[left], h) * (right - left))
    return res
height=[1,8,6,2,5,4,8,3,7]
print(container(height))