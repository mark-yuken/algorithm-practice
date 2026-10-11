def Subsets(nums):
    nums.sort()
    res=[]
    n=len(nums)
    def backtrace(s,ptr):
        res.append(s[:])#每一个分支节点都是一个组合（子集），加起来就是一个完整的子集
        for i in range(ptr,n):
            if i>ptr and nums[i]==nums[i-1]:#是在ptr及之后选，不能越界，i必须要大于ptr
                continue
            backtrace(s+[nums[i]],i+1)
    backtrace([],0)
    return res
print(Subsets([1,2,2,3]))