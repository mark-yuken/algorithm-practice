def Premutations(array):
    res=[]
    array.sort()
    used=[False]*len(array)
    def backtrace(s):
        if len(s)==len(array):
            res.append(s)
            return
        for i in range(len(array)):
            if used[i]:
                continue
            if i > 0 and array[i] == array[i-1] and not used[i-1]:#去重核心逻辑
                continue
            used[i]=True
            backtrace(s+[array[i]])
            used[i]=False
        return
    backtrace([])
    return res
print(Premutations([1,1,3,2]))