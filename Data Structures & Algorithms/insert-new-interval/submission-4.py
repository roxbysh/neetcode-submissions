class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #[[1,3],[4,6] newInterval = [2,5] -> [1,6]
        #[[2,4][6,8]] newInterval = [5,6] -> [2,4][5,8]
        #[[2,4][6,8]] newInterval = [4,5] -> [2,5][6,8]
        #[[2,3][6,8]] newInterval = [4,5] -> [2,3],[4,5],[6,8]
        l = 0
        while l < len(intervals) and newInterval[0] > intervals[l][1]: 
            l+=1
        r = len(intervals) - 1
        while r >= 0 and newInterval[1] < intervals[r][0]: 
            r-=1
        start, end = newInterval
        if l <= r:
            start = min(start, intervals[l][0])
            end = max(end, intervals[r][1])
        return intervals[:l] + [[start, end]] + intervals[r+1:]