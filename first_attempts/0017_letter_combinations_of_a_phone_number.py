dic={1:"",2:"abc",3:"def",4:"ghi",5:"jkl",6:"mno",7:"pqrs",8:"tuv",9:"wxyz"}
def conbine(s):
    result=['']
    for i in range(len(s)):
        result=[a+b for a in result for b in dic[int(s[i])]]
    return result
s=input().split('\"')
s="".join(s)
print(conbine(s))