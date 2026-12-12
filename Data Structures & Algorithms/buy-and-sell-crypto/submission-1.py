class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prev = prices[0]
        res = 0
        for i in range(1,len(prices)):
            res = max(res, prices[i] - prev)
            if prev > prices[i]:
                prev = prices[i]        
        return res