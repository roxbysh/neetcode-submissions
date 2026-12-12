class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        #[[1,2],[3,4],[5,6]]
        #[[1,2],[3,4],[5,6]] newInterval= [1,5]
        #[[2,3]] newInterval= [1,5] note this
        l = 0
        r = len(intervals)-1
        while l < len(intervals) and intervals[l][1] < newInterval[0]:
            l += 1
        r = len(intervals) - 1
        while r >= 0 and intervals[r][0] > newInterval[1]:
            r -= 1
        start, end = newInterval
        if l <= r:  # at least one interval overlaps
            start = min(start, intervals[l][0])
            end = max(end, intervals[r][1])
        return intervals[:l] + [[start, end]] + intervals[r + 1:]




