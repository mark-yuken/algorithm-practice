def longest_replacement(s:str,k:int):
    n=len(s)
    left=0
    right=0
    count={}
    res=1
    max_frequence=1
    for right in range(n):
        char=s[right]
        count[char]=count.get(char,0)+1
        max_frequence=max(max_frequence,count[char]+1)#滑动窗口里面的字母的最大出现频率
        while right-left+1-max_frequence>k:#如果需要替换的个数大于k（最优解：把剩余都换成出现频率最高的字母）
            count[left]-=1
            left+=1
        res=max(right-left+1,res)
    return res
s="ABAB"
k = 2
print(longest_replacement(s,k))