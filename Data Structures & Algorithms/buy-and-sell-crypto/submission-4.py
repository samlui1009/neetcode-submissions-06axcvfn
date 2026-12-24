class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Use 2 pointers -
        # Left: Tracking the lowest observed price
        left = 0
        # Right: For traversal 
        right = 1
        maxProfit = 0 
        while (right < len(prices)):
            if prices[left] > prices[right]:
                left = right
            maxProfit = max(maxProfit, prices[right] - prices[left])
            right +=1
        return maxProfit

        