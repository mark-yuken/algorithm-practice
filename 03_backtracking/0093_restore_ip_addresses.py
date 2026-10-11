def RestoreIP(str):
    res=[]
    def backtrace(s,rest):
        #if len(rest)>=2 and rest[0]=='0':
           # return
        if s.count('.')==4 :
            res.append(s[1:])
            return
        if rest=='':
            return
        if s.count('.')<=2:
            for i in range(len(rest)-1):
                if int(rest[:i+1]) in range(0,256):
                    if i>=1 and rest[:i+1][0]=='0':
                        break
                    backtrace(s+'.'+rest[:i+1],rest[i+1:])
        if s.count('.')==3:
            if int(rest) in range(0,256):
                if len(rest)>=2 and rest[0]=='0':
                    return
                backtrace(s+'.'+rest,'')
        return
    backtrace('',str)
    return res
print(RestoreIP("101023"))