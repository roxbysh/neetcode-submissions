class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counts = set(nums)
        maxCount = 0

        for n in nums:
            if (n-1) not in counts:
                length = 0
                while (n+length) in counts:
                    length += 1
                maxCount = max(length, maxCount)
                
                
        return maxCount
