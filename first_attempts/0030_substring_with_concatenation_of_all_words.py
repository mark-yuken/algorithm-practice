def bool_judge(s,lst):
    dic={}
    for x in lst:
       dic[x]=0
    length_of_letter=len(lst[0])
    length_of_element=len(lst)
    total_length=length_of_element*length_of_letter
    for i in range(0,length_of_letter*(length_of_element-1)+1):
        temp=s[i:i+length_of_letter]
        if temp in dic:
            dic[temp]+=1
    flag=True
    for key in dic:
        if dic[key]!=1:
            flag=False
            break
    return flag
big_string=input()
lst=eval(input())
length_of_letter=len(lst[0])
length_of_element=len(lst)
total_length=length_of_element*length_of_letter
result=[]
for i in range(0,len(big_string)-total_length+1):
    s=big_string[i:i+total_length]
    if bool_judge(s,lst):
        result+=[i]
print(result)