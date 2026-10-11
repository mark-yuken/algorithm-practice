dic={')':'(','}':'{',']':'['}
def match_or_not(s):
    stack=[]
    if s=="":
        return False
    for x in s:
        if x in dic:
            top_one=stack.pop() if stack else"1"
            if top_one!=dic[x]:
                return False
            else:
                stack.pop()
        else:
            stack=stack.append(x)
    return not stack
s=input().split('\"')
s="".join(s)
print(match_or_not(s))