def generator(n):
    if n==1:
        return ["()"]
    return [x+"()" for x in generator(n-1)]+["("+x+")" for x in generator(n-1)]+["()"+x for x in generator(n-1)]
#n=int(input())
#print(set(generator(n)))
#以上的代码是错误的，少了一些情况，正确方法是用递归。
result = []
n=int(input())
def f(left,right,s=""):
    if left==0 and right==0:
        result.append(s)
        return
    if left>0:
         f(left-1,right,s+"(")
    if right>left:
         f(left,right-1,s+")")
f(n,n)
print(result)
