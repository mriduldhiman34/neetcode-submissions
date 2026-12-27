class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestBuy = prices[0]
        maxProfit = 0
        for i in range(len(prices)):
            if prices[i] < bestBuy:
                bestBuy = prices[i]
            if maxProfit < (prices[i] - bestBuy):
                maxProfit = prices[i] - bestBuy
        return maxProfit
            