from _heapq import heappop
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [] 
        for i in range(0,len(stones)):
            heapq.heappush(heap,-stones[i])
        while len(heap) > 1:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)
            if x==y:
                continue
            else:
                heapq.heappush(heap,-abs(x-y))
        
        return -heapq.heappop(heap) if len(heap) == 1 else 0 
            