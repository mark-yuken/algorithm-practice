l1=list(input())
l2=list(input())
l1=[i for i in l1 if i!='[' and i!=']' and i!=',']
re1=list(reversed(l1))
l2=[i for i in l2 if i!='[' and i!=']' and i!=',']
re2=list(reversed(l2))
str1=""
for i in re1:
    str1+=i
str2=""
for i in re2:
    str2+=i
a=int(str1)+int(str2)
b=[i for i in str(a)]
b=list(reversed(b))
answer=[int(i) for i in b]
print(answer)
