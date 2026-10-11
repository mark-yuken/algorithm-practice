def Parentheses(n):
    result=[]
    def Backtrace(s,open,close):
        if len(s)==2*n:
            result.append(s)
        if open<n:
            Backtrace(s+'(',open+1,close)
        if open>close:
            Backtrace(s+')',open,close+1)
    Backtrace('',0,0)
    return result
print(Parentheses(3))