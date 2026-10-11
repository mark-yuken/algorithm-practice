def ThreeSum(lst):#手动去重版本
    n=len(lst)
    lst.sort()
    result=[]
    for i in range(n):
        if i>=1 and lst[i]==lst[i-1]:
            continue
        lptr,rptr=i+1,n-1
        while lptr<rptr:
            if lst[i]+lst[lptr]+lst[rptr]==0:
                result.append([lst[i],lst[lptr],lst[rptr]])
                if lst[lptr]==lst[lptr+1]:
                    while lptr<rptr and lst[lptr]==lst[lptr+1]:
                        lptr+=1
                elif lst[rptr]==lst[rptr-1]:
                    while lptr<rptr and lst[rptr]==lst[rptr-1]:
                        rptr-=1
                lptr+=1
                rptr-=1
            elif lst[i]+lst[lptr]+lst[rptr]<0:
                lptr+=1
            elif lst[i]+lst[lptr]+lst[rptr]>0:
                rptr-=1
    return result
def TSum(lst):#用set去重版本
    n = len(lst)
    lst.sort()
    resultset=set()
    for i in range(n):
        lptr,rptr=i+1,n-1
        while lptr<rptr:
            if lst[i]+lst[lptr]+lst[rptr]==0:
                resultset.add((lst[i],lst[lptr],lst[rptr]))
                lptr+=1
                rptr-=1
            elif lst[i]+lst[lptr]+lst[rptr]<0:
                lptr+=1
            elif lst[i]+lst[lptr]+lst[rptr]>0:
                rptr-=1
    return [list(x) for x in resultset]
lst=[-1,0,1,2,-1,-4]
print(TSum(lst))