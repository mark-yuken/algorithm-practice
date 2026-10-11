def dynmic_p(nums1:list[int],nums2:list[int]):
    m,n=len(nums1),len(nums2)
    dp=[[0 for _ in range(n+1)] for _ in range(m+1)]#dp[i][j]指：
                                                    #nums1里面0~i和
                                                    # nums2里面0～j之间
                                                    #最长公共后缀
    max_len=0
    for i in range(1,m+1):
        for j in range(1,n+1):
            if nums1[i-1]==nums2[j-1]:
                dp[i][j]=dp[i-1][j-1]+1
            else:
                dp[i][j]=0
            max_len=max(max_len,dp[i][j])
    return max_len
nums1 = [1,2,3,2,1]
nums2 = [3,2,1,4,7]
nums3 = [0,0,0,0,0]
nums4 = [0,0,0,0,0]
print(dynmic_p(nums1,nums2))