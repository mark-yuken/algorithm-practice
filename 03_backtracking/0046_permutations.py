def Premutations(array):
    res=[]
    def backtrace(s):
        if len(s)==len(array):
            res.append(s[:])
            return
        for i in range(len(array)):
            backtrace(s+[array[i]]) if array[i] not in s else None
        return
    backtrace([])
    return res
print(Premutations([1,2,3]))