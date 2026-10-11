def min_substring(s:str,t:str):#错误的
    n=len(s)
    left=0
    right=0
    count_s={}
    count_t={}
    min_left=0
    min_right=0
    min_len=n
    for c in t:
        count_t[c]=count_t.get(c,0)+1

    while True:
        count_s[s[right]]=count_s.get(s[right],0)+1
        flag = 0
        for c in t:#判断当前滑动窗口是否合法**问题出在有可能同时多和少元素
            if count_s.get(c, 0) < count_t[c]:
                flag = 1#有少元素
                break
            if count_s.get(c, 0) > count_t[c]:
                flag = 2#多元素了
                break
        if flag == 1:
            right += 1
            continue
        if flag == 2:
            count_s[s[left]] -= 1
            left += 1
            continue
        min_len=min(min_len,right-left+1)
        if min_len==right-left+1:
            min_left=left
            min_right=right
    return s[min_left:min_right+1]

def truth(s:str,t:str):
    need={}
    for i in t:
        need[i]=need.get(i,0)+1
    need_tol=len(need)
    window={}
    valid=0
    left=0
    right=0
    min_len=float('inf')
    res=(0,0)
    for  right in range(len(s)):#每次向右扩张1格
        char=s[right]
        window[char]=window.get(char,0)+1
        if char in need and window[char]==need[char]:
            valid+=1

        while valid==need_tol:#收紧左边直至不合法
            if valid == need_tol:  # 合法窗口就更新结果
                min_len = min(min_len, right - left + 1)
                if min_len == right - left + 1:
                    res = (left, right)
            c=s[left]
            left+=1
            if c in need and window[c]==need[c]:
                valid-=1
            window[c] -= 1
    return "" if min_len==float('inf') else s[res[0]:res[1]+1]




s = "ADOBECODEBANC"
t = "ABC"
print(truth('a','a'))
