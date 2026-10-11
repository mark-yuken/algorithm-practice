def closestNum(lst,target):
    n=len(lst)
    i=0
    result=0
    for i in range(n):
        lptr=i+1
        rptr=n-1
        while lptr<rptr:
            sum=lst[i]+lst[lptr]+lst[rptr]
            if sum==target:
                return sum
            else:
                result=sum if abs(target-sum)<abs(target-result) else result
                if sum>target:
                    rptr-=1
                else:
                    lptr+=1
    return result
lst=[-1,2,1,-4]
print(closestNum(lst,1))