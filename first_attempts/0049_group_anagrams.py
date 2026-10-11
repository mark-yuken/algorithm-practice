def sorted_str(s):
    temp=list(sorted(s))
    return "".join(temp)
def fenzu(lst):
    dic={}
    for i in lst:
        if sorted_str(i) not in dic:
            dic[sorted_str(i)]=[i]
        else:
            dic[sorted_str(i)]+=[i]
    result=[]
    for v in dic.values():

        result+=[v]
    return result
print(fenzu(["eat", "tea", "tan", "ate", "nat", "bat"]))