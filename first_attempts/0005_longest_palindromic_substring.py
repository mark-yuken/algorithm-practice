def is_huiwen(lst):
    if list(reversed(lst))==lst:
        return True
    else:
        return False
s=eval(input())
lst=list(s)
maxl=0
longl=[]
for i in range(0,len(lst)):
    a=[]
    for j in range(i,len(lst)):
        a=lst[i:j+1]
        if is_huiwen(a):
            maxl=max(maxl,len(a))
            if maxl==len(a):
                longl=a
print(longl)
