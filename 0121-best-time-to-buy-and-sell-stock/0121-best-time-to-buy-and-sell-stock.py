class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = 0
        sell = 1
        result = 0

        while sell < len(prices):
            result = max(result, prices[sell] - prices[buy])
            if prices[sell] < prices[buy]:
                buy = sell
            sell += 1
        
        return result
        