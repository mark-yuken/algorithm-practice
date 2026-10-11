def max_length(lst):
    result=len(lst[0])
    for i in range(len(lst)):
        temp=len(lst[i])
        result=min(temp,result)
    return result
lst=eval(input())
co=""
flag=True
for i in range(max_length(lst)):
    temp=lst[0][i]
    for j in range(1,len(lst)):
        if lst[j][i]!=temp:
            flag=False
            break
    if flag==False:
        break
    else:
        co+=temp
print(f'\"{co}\"')