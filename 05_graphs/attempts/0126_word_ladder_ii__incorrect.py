def WordLadder(beginword,endword,wordList):
    res=[]
    n=len(wordList)
    def isValid(s1,s2):
        counter=0
        m=len(s1)
        for i in range(m):
            if s1[i]!=s2[i]:
                counter+=1

        return counter==1
    used=[False]*n
    def backtrace(s):
        if s[-1]==endword:
            res.append(s[:])
            return
        for i in range(n):
            if not used[i]:
                if isValid(s[-1],wordList[i]):
                    used[i]=True
                    backtrace(s+[wordList[i]])
                    used[i]=False
        return
    backtrace([beginword])
    shortest=[]
    minlen=len(res[0])
    for i in res:
        minlen=min(minlen,len(i))
    for i in res:
        shortest.append(i[:]) if len(i)==minlen else None
    return shortest
print(WordLadder("hit","cog",["hot","dot","dog","lot","log","cog"]))