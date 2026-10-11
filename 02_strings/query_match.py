def QueryMatch(s,p):
    if s==p:
        return True
    if (not s and  p) or (not p and s):
        return False
    if len(p)==1 :
        return s==p
    if len(p)>=2 and p[1]=='?':
        if len(p)==2:
            return s==p[0]
        if len(p)>=3:
            return QueryMatch(s,p[2:]) or QueryMatch(s,p[0]+p[2:])
    return s[0]==p[0] and QueryMatch(s[1:],p[1:])
print(QueryMatch('d','as?d'))

