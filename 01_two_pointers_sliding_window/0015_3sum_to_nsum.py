def ThreeSum(nums:list[int]):
    nums.sort()
    n=len(nums)
    res=[]
    for i in range(n-2):#fix the first ptr
        j=i+1
        k=n-1
        while j<k:
            if nums[i]+nums[j]+nums[k]==0:
                res.append([nums[i],nums[j],nums[k]])
                while j<k and nums[j]==nums[j+1]:#去重
                    j+=1
                while j<k and nums[k]==nums[k-1]:
                    k-=1
                j+=1
                k-=1
            if nums[i]+nums[j]+nums[k]<0:
                if nums[k]<=0:
                    break
                j+=1
            if nums[i]+nums[j]+nums[k]>0:
                if nums[j]>=0:
                    break
                k-=1
    return res
nums = [-1,0,1,2,-1,-4]
print(ThreeSum(nums))

def NSum(nums:list[int],aim:int,k:int):
    n=len(nums)
    nums.sort()
    def itera(start,target,k):
        res=[]
        #proning
        if start>=n-1 or (nums[start]>0 and target<=0):
            return []
        #补充剪枝
        if nums[start] * k > target:
            return []
        if nums[-1] * k < target:
            return []
        if k==2:
            l=start
            r=n-1
            while l<r:
                if nums[l]+nums[r]==target:
                    res.append([nums[l],nums[r]])
                    l+=1
                    r-=1
                    #去重
                    while nums[l]==nums[l+1] and l<r:
                        l+=1
                    while nums[r]==nums[r-1] and l<r:
                        r-=1
                if nums[l]+nums[r]<target:
                    l+=1
                if nums[l]+nums[r]>target:
                    r-=1
            return res
        for i in range(start,n):#可以把n改成n-k+1，因为如果剩余少于k个,一定不行
            if start<i and nums[i-1]==nums[i]:#去重；第一个不能去掉，把后面的去掉
                continue
            for combi in itera(i+1,target-nums[i],k-1):
                res.append([nums[i]]+combi)
        return res
    return itera(0,aim,k)
print(NSum(nums,0,3))
def NSum_backtrace(nums:list[int],aim:int,m:int):
    n=len(nums)
    nums.sort()
    def backtrace(start,target,k):
        res = []
        if start>n:
            return []
        if k==1:
            for ptr in range(start,n):
                if nums[ptr]==target:
                    return [[nums[ptr]]]
            return []
        for i in range(start,n):
            if i>start and nums[i]==nums[i-1]:
                continue
            for combi in backtrace(i+1,target-nums[i],k-1):
                res.append([nums[i]]+combi)
        return res
    return backtrace(0,aim,m)
print(NSum_backtrace(nums,0,3))


