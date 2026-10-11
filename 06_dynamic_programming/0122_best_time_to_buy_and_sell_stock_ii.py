def stock(prices:list[int]):
    n=len(prices)
    dp=[[0 for i in range(2)] for _ in range(n+1)]
    dp[1][0]=0#dp[i][0]:when ith day ends, i don't have any stock in hand
    dp[1][1]=-prices[0]#dp[i][1]:when ith day ends, i have a stock in hand
    for i in range(2,n+1):
        dp[i][0]=max(dp[i-1][0],dp[i-1][1]+prices[i-1])
        dp[i][1]=max(dp[i-1][1],dp[i-1][0]-prices[i-1])
    return dp[n][0]

def compressed_dp(prices:list[int]):#把i这个维度压缩掉
    n=len(prices)
    cash=0
    hold=-prices[0]
    for price in prices:
        new_cash=max(cash,hold+price)
        hold=max(hold,cash-price)
        cash=new_cash
    return cash

prices = [7,1,5,3,6,4]
prices2=[1,2,3,4,5]
print(stock(prices2))
print(compressed_dp(prices))