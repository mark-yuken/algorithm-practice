def Sbusets(nums):
    result=[]
    n=len(nums)
    def Combinations(n, k):
        res = []
        def backtrace(s, ptr):
            if len(s) == k:
                res.append(s[:])
                return
            if ptr >= n:
                return
            for i in range(ptr, n):
                backtrace(s + [nums[i]], i + 1)
        backtrace([], 0)
        return res
    for x in range(0,n+1):#遍历元素个数位0到n的组合
        result+=Combinations(n,x)
    return result
print(Sbusets([1,2,3,4,5,6]))