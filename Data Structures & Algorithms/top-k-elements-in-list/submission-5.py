class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}

        for i in nums:
            freqMap[i] = freqMap.get(i, 0) + 1 

        pq = []

        for i in freqMap:
            heapq.heappush(pq, (freqMap[i], i))
            if len(pq) > k:
                heapq.heappop(pq)
        res = []
        for i in range(k):
            res.append(heapq.heappop(pq)[1])
        
        return res