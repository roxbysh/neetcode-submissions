class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #create min heap of distances from 0,0
        
        minH = []
        x1 = 0
        y1 = 0
        #for loop all point and determine distance and add minheap o(nlogn)
        for i, v in enumerate(points):
            x2, y2 = v
            curDist = math.sqrt(pow(x1 - x2,2) + pow(y1 - y2,2))
            heapq.heappush(minH,(curDist, i))
        
        #res array  
        res = []
        
        # while len of res arrays < k pop from min heap and add to res
        while len(res) < k:
            res.append(points[heapq.heappop(minH)[1]])
        return res

        