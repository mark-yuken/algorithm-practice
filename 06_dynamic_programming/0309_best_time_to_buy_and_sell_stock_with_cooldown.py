def stock(prices: list[int]):
        n = len(prices)
        dp = [[0 for i in range(2)] for _ in range(n + 1)]
        dp[1][0] = 0
        dp[1][1] = -prices[0]
        for i in range(2, n + 1):
            dp[i][0] = max(dp[i - 1][0], dp[i - 1][1] + prices[i - 1])
            dp[i][1] = max(dp[i - 1][1], dp[i - 2][0] - prices[i - 1])
        return dp[n][0]
prices=[1,2,3,0,2]
prices2=[1]
print(stock(prices))
