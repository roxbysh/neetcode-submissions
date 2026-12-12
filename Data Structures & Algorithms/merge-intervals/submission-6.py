class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1:
            return intervals
        result = []
        firstSort = sorted(intervals, key=lambda a: a[0]) 
        cur = firstSort[0]
        #postProcessing compbine based on second
        for i in range(1,len(firstSort),1):
            #check second number
            if cur[1] >= firstSort[i][0]:
                cur[1] = max(cur[1],firstSort[i][1])
            else:
                result.append(cur) 
                cur = firstSort[i]
        result.append(cur)
        return result