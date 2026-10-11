def GrayCode(n):
    def Isvalid(n1,n2):
        b1,b2=f'{n1:#07b}'[2:],f'{n2:#07b}'[2:]
        counter=0
        n=len(b1)
        for i in range(n):
            if b1[i]!=b2[i]:
                counter+=1
        if counter==1:
            return True
        return False
    res=[]
    template=[j for j in range(2**n)]
    used=[False for j in range(2**n)]
    used[0]=True
    def backtrace(s):
        if len(s)==2**n :
            res.append(s[:]) if Isvalid(0,s[-1]) else None
            return

        for i in range(1,2**n):
            if not used[i] and Isvalid(s[-1],template[i]):
                used[i]=True
                backtrace(s+[template[i]])
                used[i]=False
        return
    backtrace([0])
    return res
print(GrayCode(2))
