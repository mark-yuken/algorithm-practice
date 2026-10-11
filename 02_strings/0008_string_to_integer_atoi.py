def MyAtoi(str):
    result=0
    sign=1
    i=0
    while i<len(str) and str[i] ==' ':
        i+=1
    if i<len(str) :
        if str[i]=='-':
           sign=-1
           i+=1
        elif str[i]=='+':
            sign=1
            i+=1
        else:
            sign=1
    while i<len(str) and str[i]=='0':
        i+=1
    result=sign*result
    while i<len(str) and str[i] in '1234567890':
        result=10*result+int(str[i]) if sign==1 else 10*result-int(str[i])
        i+=1
        if result>=2**31-1:
            return 2**31-1
        elif result<=-2**31:
            return -2**31
    return result
str=input('Input a string here:')
print(MyAtoi(str))

