class MedianFinder:

    def __init__(self):
        self.minHeap = [] #right side of the array (minheap)
        self.maxHeap = [] #left of the array (maxheap)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxHeap, -num)
        heapq.heappush(self.minHeap,-heapq.heappop(self.maxHeap))

        if len(self.minHeap) > len(self.maxHeap):     # ✅ right side too big → move one back left
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))

    def findMedian(self) -> float:
        if len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]
        return (-self.maxHeap[0] + self.minHeap[0]) / 2



    # [3, 2, 1, 3 ,3]

    # [3]
    # [2]

    # 2.5

    # [3,1]  1, 2 ,3 
    # [2] <- there is the median

    # [3,1]
    # [2,5] 1,2,3,5
    # 2.5

    # 1,1,2,3,4
    # [1, 1] #left of the array (maxheap)
    # [ 2, 3] #right side of the array (minheap)
