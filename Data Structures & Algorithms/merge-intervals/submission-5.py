class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) <= 1:
            return intervals
        intervals.sort(key=lambda x:x[0])
        current = intervals[0]

        res = []
        for i in range(1,len(intervals)):
            if current[1] >= intervals[i][0]:
                current[1] = max(intervals[i][1], current[1])
            else:
                res.append(current)
                current = intervals[i]
        res.append(current)
        return res
            