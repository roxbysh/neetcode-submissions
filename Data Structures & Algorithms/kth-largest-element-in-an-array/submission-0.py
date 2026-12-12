class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for i in nums:
            heapq.heappush(heap,-i)
        res = 0
        for i in range(k):
            res = heapq.heappop(heap) * -1
        return res