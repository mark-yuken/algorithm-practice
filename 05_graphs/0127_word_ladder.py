from collections import deque
def shortest(wordlist,beginword,endword):
    l=len(wordlist)
    used=[False]*l
    counter=0
    def is_the_next(a,b):
        l=len(a)
        m=len(b)
        if l!=m:
            return False
        counter=0
        for i in range(l):
            if a[i]!=b[i]:
                counter+=1
                if counter>=2:
                    return False
        if counter==1:
            return True
        return False
    #construct the graph
    queue=deque([beginword])
    while queue:
        counter+=1
        for i in range(len(queue)):
            word=queue.popleft()
            for item in range(l):#问题在这里，我们每次都要遍历wordlist来查找下一层，极慢
                if  not used[item] and is_the_next(word,wordlist[item]):
                    if wordlist[item]==endword:
                        return counter
                    queue.append(wordlist[item])
                    used[item]=True#由于不能在遍历过程中直接wordlist.remove()，所以只能用标记数组
    return 0
def shortest_advanced(wordlist,beginword,endword):
    wordset=set(wordlist)
    wordset.remove(beginword) if beginword in wordset else None
    counter=0
    queue=deque([beginword])
    while queue:
        counter+=1
        for i in range(len(queue)):
            word=queue.popleft()
            for j in range(len(word)):
                for m in 'qwertyuiopasdfghjklmnbvcxz':#先生成，再查找
                    new_word=word[:j]+m+word[j+1:]
                    if new_word in wordset:
                        if new_word==endword:
                            return counter+1#
                        queue.append(new_word)
                        wordset.remove(new_word)#删除防止回头成环
    return 0
