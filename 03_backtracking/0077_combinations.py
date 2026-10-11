def Combinations(n,k):
    res=[]
    template=[i for i in range(1,n+1)]
    def backtrace(s,ptr):
        if len(s)==k:
            res.append(s[:])
            return
        if ptr>=n:
            return
        for i in range(ptr,n):
            backtrace(s+[template[i]],i+1)
    backtrace([],0)
    return res
print(Combinations(4,2))