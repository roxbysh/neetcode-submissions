class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)
        print(self.heap)

    def add(self, val: int) -> int:
        if len(self.heap) == self.k and self.heap[0] < val:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        elif len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        return self.heap[0]
        
