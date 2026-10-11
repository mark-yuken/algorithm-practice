from collections import defaultdict
def findLadder(beginword,endword,wordlist):
    fatherdic=defaultdict(list)
    wordset=set(wordlist)
    def isValid(s1,s2):
        counter=0
        m=len(s1)
        for i in range(m):
            if s1[i]!=s2[i]:
                counter+=1
        return counter==1
    def bfs():
        currentlayer={beginword}
        nextlayer=defaultdict(list)
        flag=False
        while currentlayer and not flag:
            nextlayer = defaultdict(list)
            for x in currentlayer:
                if x in wordset:
                    wordset.remove(x)
            for i in currentlayer:
                for j in wordset:
                   if isValid(i,j):
                       nextlayer[j].append(i)
                       if j==endword:
                           flag=True
            for child,father in nextlayer.items():
                fatherdic[child].extend(father)
            currentlayer=nextlayer.keys()
        if not flag:
            return []
    bfs()
    res=[]
    def dfs(s,path):#这是从后向前找路，效率更高：如果从beginword开始找的话，可能会遇到死路；但是从后向前走的话，路一定是通的
        if s==beginword:
            res.append(path[::-1])
            return
        for father in fatherdic[s]:
            dfs(father,path+[father])
        return
    dfs(endword,[endword])
    return res
print(findLadder("hit","cog",["hot","dot","dog","lot","log","cog"]))