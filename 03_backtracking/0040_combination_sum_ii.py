def Csum(candidates,target):
    candidates.sort()
    res=[]
    def backtrace(s,rest,ptr):
        if rest==0:
            res.append(s[:]) if s[:] not in res else None
            return
        if rest<0:
            return
        for i in range(ptr,len(candidates)):
            backtrace(s+[candidates[i]],rest-candidates[i],i+1)
        return
    backtrace([],target,0)
    return res
print(Csum([10,1,2,7,6,1,5],8))