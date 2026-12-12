class MedianFinder:

    def __init__(self):
        self.small = [] # is a max heap
        self.large = [] # is a min heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        else:
            return (-self.small[0] + self.large[0])/2
        
        

    # [1,2,3] median = 2
    # insert 1: [1][] -> [][1] -> [1][]
    # insert 2: [1,2][] -> [1][2] -> [1][2]
    # insert 3 [1,3][2] -> [1][2,3]-> [1,2][3]