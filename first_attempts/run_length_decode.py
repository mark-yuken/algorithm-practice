import re
def to_unzip(s):
    result=""
    p1=r'[0-9]+'
    num=re.findall(p1,s)
    p2=r'[a-zA-Z]+'
    char=re.findall(p2,s)
    length=len(num)
    for i in range(length):
        temp=char[i]*(int(num[i]))
        result+=temp
    return result
s=input("Input the string that you wanna unzip\n")
print(to_unzip(s))
