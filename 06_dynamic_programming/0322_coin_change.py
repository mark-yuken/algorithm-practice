#先用贪心。呃呃。贪心不能用比如coins=[1,3,4],amount=6会算错
def greedy(coins:list,amount):
    counter=0
    coins.reverse()
    for i in range(0,len(coins)):
        counter+=(amount//coins[i])
        amount%=coins[i]
    if amount!=0:
        return -1
    return counter
#再用DP
def dynmic_p(coins:list,amount:int):
    dp=[float('inf')] * (amount+1)
    dp[0]=0
    for i in range(1,amount+1):
        for coin in coins:
            if coin<=i:
                dp[i]=min(dp[i],dp[i-coin]+1)
    if dp[amount]==float('inf'):
        return -1
    return dp[amount]




coins=[1,2,5]
coins2=[1,3,4]
amount=6
print(dynmic_p(coins2,amount))
