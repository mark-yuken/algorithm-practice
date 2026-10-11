def longest(s:str):
    n=len(s)
    left_idx,right_idx=0,0
    res=1
    map={}
    for right_idx in range(n):
       char=s[right_idx]
       if char in map and map[char]>=left_idx:
           left_idx=map[char]+1
       map[char]=right_idx
       res=max(res,right_idx-left_idx+1)
    return res
s="abcabcbb"
print(longest(s))