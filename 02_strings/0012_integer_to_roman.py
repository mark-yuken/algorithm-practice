def Conversion(n):
    result=""
    result+='M'*(n//1000)
    n-=(n//1000)*1000
    hun=n//100
    if hun==9:
        result+='CM'
    elif hun>=5 and hun<=8:
        result=result+'D'+'C'*(hun-5)
    elif hun==4:
        result+='CD'
    else:
        result+='C'*hun
    n=n-hun*100
    ten=n//10
    if ten==9:
        result+='XC'
    elif ten>=5 and ten<=8:
        result=result+'L'+'X'*(ten-5)
    elif ten==4:
        result+='XL'
    else:
        result+='X'*ten
    n=n-ten*10
    if n==9:
        result+='IX'
    elif n>=5 and n<=8:
        result=result+'V'+'I'*(n-5)
    elif n==4:
        result+='IV'
    else:
        result+='I'*n
    return result
n=int(input('Input an integer:'))
print(Conversion(n))