def is_valid(s):
    stck=[]
    for char in s:
        if char=="(":
            stck+=["("]
        else:
            last_one=stck.pop() if stck else "1"
            if last_one!="(":
               return False
    if not stck :
        return True
    else:
        return False
strg=input()
length=len(strg)
longest=""
max_length=0
for i in range(length-1):
    for j in range(i,length):
        my_slice=strg[i:j+1]
        if is_valid(my_slice):
            max_length=max(max_length,len(my_slice))
            if max_length==len(my_slice):
                longest=my_slice
print(f'\"{longest}\"')