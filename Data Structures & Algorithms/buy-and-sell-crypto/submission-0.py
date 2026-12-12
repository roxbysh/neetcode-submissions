class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimumPrice = sys.maxsize
        maxProfit = 0
        for i in prices:
            minimumPrice = min (minimumPrice, i)
            maxProfit = max(i - minimumPrice, maxProfit)
        return maxProfit