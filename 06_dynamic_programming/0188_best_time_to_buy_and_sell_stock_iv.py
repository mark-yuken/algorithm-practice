def make_a_fortune_from_stock(k:int,prices:list[int]):
    n = len(prices)
    m = min(k, n // 2)
    cash=[0 for _ in range(m+1)]# cash[j]：完成 j 次交易后的最大利润
    hold=[-float('inf') for _ in range(m+1)]#hold[j]完成j次交易后的最大利润
    for price in prices:
        for j in range(1,m+1):
            cash[j]=max(cash[j],hold[j]+price)
            hold[j]=max(hold[j],cash[j-1]-price)
    return cash[m]

def stock(k:int,prices:list[int]):#错误:买卖是交替进行的，不能搞成两个独立的维度
    n=len(prices)
    m=min(k,n//2)
    cash=[[0 for _ in range(m+1)] for _ in range(m+1)]
    hold=[[-float('inf') for _ in range(m+1)] for _ in range(m+1)]
    for price in prices:
        for i in range(1,m+1):
            for j in range(1,m+1):
                new_cash=max(cash[i][j],hold[i][j-1]+price)
                hold[i][j]=max(hold[i][j],cash[i-1][j]-price)
                cash[i][j]=new_cash

    return cash[m][m]

k = 2
prices = [2,4,1]
prices2=[3,2,6,5,0,3]
prices3=[3,2,1]
print(make_a_fortune_from_stock(k,prices2))

