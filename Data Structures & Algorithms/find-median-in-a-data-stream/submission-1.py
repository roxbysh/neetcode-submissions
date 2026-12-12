class MedianFinder:
    def __init__(self):
        # small_half is a max-heap (we use negative numbers)
        self.small_half = [] 
        # large_half is a min-heap
        self.large_half = []

    def addNum(self, num: int) -> None:
        # 1. Push to max-heap first
        heapq.heappush(self.small_half, -num)
        
        # 2. Make sure every num in small_half <= every num in large_half
        # Pop from small_half and push to large_half
        val = -heapq.heappop(self.small_half)
        heapq.heappush(self.large_half, val)
        
        # 3. Maintain size balance (small_half can have at most 1 more than large_half)
        if len(self.large_half) > len(self.small_half):
            val = heapq.heappop(self.large_half)
            heapq.heappush(self.small_half, -val)

    def findMedian(self) -> float:
        if len(self.small_half) > len(self.large_half):
            return float(-self.small_half[0])
        return (-self.small_half[0] + self.large_half[0]) / 2.0