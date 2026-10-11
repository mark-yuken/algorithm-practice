def str_multiply(s1,s2):
    len1=len(s1)
    len2=len(s2)
    result=[0]*(len1+len2)
    for i in range(1,len1+1):
        a=int(s1[len1-i])
        for j in range(1,len2+1):
            b=int(s2[len2-j])
            temp=result[len1+len2-i-j+1]
            result[len1+len2-i-j+1]=(temp+a*b)%10
            result[len1+len2-i-j]=result[len1+len2-i-j]+(temp+a*b)//10
    result=[f'{x}' for x in result]
    return "".join(result)
print(str_multiply('256','699'),end='')