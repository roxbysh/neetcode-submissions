class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # [[1,3],[1,5],[6,7]] -> [1,5],[6,7]
        # [[1,3]] -> [[1,3]]
    
        if len(intervals) == 1:
            return intervals
        result = []
        sortIntervals = sorted(intervals, key=lambda key: key[0])
        print(sortIntervals)
        
        cur = sortIntervals[0]

        for i in range(1, len(sortIntervals)):
            if cur[1] >= sortIntervals[i][0]:
                cur[1] = max(sortIntervals[i][1],cur[1])
            else: 
                result.append(cur)
                cur = sortIntervals[i]
        result.append(cur)
        return result
            