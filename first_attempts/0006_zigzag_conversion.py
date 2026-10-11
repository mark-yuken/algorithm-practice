def convert(s,n):
    lst=[]
    for i in range(0,n):
        for j in range(0,len(s)):
            if j%(2*n-2)==i:
                lst+=s[j]
    result="".join(lst)
    return result
s,n=eval(input())
print(f'\"{convert(s, n)}\"')