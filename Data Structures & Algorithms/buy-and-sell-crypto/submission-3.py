class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0 
        right = 1
        max_profit = 0
        while (right < len(prices)):
            if prices[left] > prices[right]:              
                left = right
            profit = prices[right] - prices[left]
            max_profit = max(profit, max_profit)
            right += 1
        print(max_profit)
        return max_profit