def Subset(nums):
    res=[]
    nums.sort()
    n=len(nums)
    used=[False]*n
    def backtrace(s,ptr):
        res.append(s[:])
        if len(s)==n:
            return
        for i in range(ptr,n):
            if i>=1 and not used[i-1] and nums[i]==nums[i-1]:
                continue
            used[i]=True
            backtrace(s+[nums[i]],i+1)
            used[i]=False
        return
    backtrace([],0)
    return res
print(Subset([2,1,2]))