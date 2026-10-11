import math
def longest(s):
    length=0
    for start in range(len(s)):
        a=""
        for i in range(start,len(s)):
            if s[i] not in a:
                a+=s[i]
            else:
                break
        length=max(length,len(a))
    return length
s=input()
print(longest(s))