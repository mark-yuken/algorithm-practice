def stock(prices:list[int]):
    n=len(prices)
    res=0
    min_price=prices[0]
    for i in range(n-1):
        min_price=min(min_price,prices[i])
        profit=max(prices[i+1:])-min_price
        res=max(res,profit)
    return res
prices = [7,1,5,3,6,4]
prices2=[7,6,4,3,1]
print(stock(prices2))