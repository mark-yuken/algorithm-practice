s=eval(input())
s=s.lstrip()
if s[0]=='+':
    sign=1
if s[0]=='-':
    sign=-1
else:
    sign=1
s=s.lstrip('0')
lst=[]
for i in s:
    if i in '0123456789':
        lst+=[i]
    else:
        break
result="".join(lst)
print(result)