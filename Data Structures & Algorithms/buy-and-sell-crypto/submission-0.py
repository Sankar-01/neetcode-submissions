class Solution:
    def maxProfit(self, price: List[int]) -> int:
        n=len(price)
        max_profit=0

        buy = 0
        for i in range(n):
            if price[buy]>price[i]:
                buy=i
            max_profit=max(max_profit,price[i]-price[buy])
        return max_profit