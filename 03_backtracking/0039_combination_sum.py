def Combinations(candidates,target):
    res=[]
    def backtrace(s,rest,ptr):
        if rest<0 or ptr>=len(candidates):
            return
        if rest==0:
            res.append(s[:])
            return
        for i in range(ptr,len(candidates)):
            s+=[candidates[i]]
            backtrace(s,rest-candidates[i],i)
            s.pop()

    backtrace([],target,0)
    return res
print(Combinations([3,2,6,7],7))