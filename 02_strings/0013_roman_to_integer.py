def Conversion(s):
    result=0
    i=0
    while i<=len(s)-1:
        if s[i]=='M':
            result+=1000
        elif s[i]=='C':
            if 'M' in s[i:]:
                i+=1
                result+=900
            elif 'D' in s[i:]:
                i+=1
                result+=400
            else:
                result+=100
        elif s[i]=='D':
            result+=500
        elif s[i]=='L':
            result+=50
        elif s[i]=='X':
            if 'C' in s[i:]:
                i+=1
                result+=90
            elif 'L' in s[i:]:
                i+=1
                result+=40
            else:
                result+=10
        elif s[i]=='V':
            result+=5
        else:
            if 'X' in s[i:]:
                i+=1
                result+=9
            elif 'V' in s[i:]:
                i+=1
                result+=4
            else:
                result+=1
        i+=1
    return result
s=input('Input a Roman integer:')
print(Conversion(s))
