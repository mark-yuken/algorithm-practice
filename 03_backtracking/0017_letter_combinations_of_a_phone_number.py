def Result(nums):
    dic={1:'',2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz'}
    if not nums:
        return []
    if len(nums)==1:
        return [item for item in dic[int(nums)]]
    lastNum=int(nums[-1])
    restNums=nums[:-1]
    result=[]
    for j in dic[lastNum]:
        for i in Result(restNums):
            result.append(i+j)
    return result
nums='234'
print(Result(nums))