class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        h = n/2 
        freqmap = {}
        for i in nums:
            freqmap[i] = freqmap.get(i,0) + 1
            if freqmap[i] > h:
                return i
        return n