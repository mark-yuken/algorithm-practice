def combination_iter(nums,k):
    res=[]
    stack=[([],0)]
    n=len(nums)
    while stack:
        path,ptr=stack.pop()
        if ptr>=n:
            continue
        if len(path)==k:
            res.append(path[:])
            continue
        for i in range(ptr,n):
            stack.append((path+nums[i],i+1))
    return res.reverse()
def combination_iter_two(nums,k):
    res=[]
    stack=[([],0,0)]
    n=len(nums)
    while stack:
        path,ptr,state=stack.pop()
        if state==0:
            if len(path)==k:
                res.append(path[:])
                continue
            if ptr>=n:
                continue
            stack.append((path,ptr,1))
        elif state==1:
            if ptr>=n:
                continue
            stack.append((path,ptr+1,1))
            stack.append((path+[nums[ptr]],ptr+1,0))
    return res