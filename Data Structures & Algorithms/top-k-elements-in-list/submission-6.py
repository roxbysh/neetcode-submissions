class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for i in nums:
            freqMap[i] = freqMap.get(i, 0) +1
        queue = []
        for i in freqMap:
            heapq.heappush(queue, (-freqMap.get(i,0), i))
        res = []
        for i in range(k):
            res.append(heapq.heappop(queue)[1])
        return res