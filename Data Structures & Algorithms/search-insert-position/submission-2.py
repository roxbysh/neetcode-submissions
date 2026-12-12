class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if len(nums) == 0:
            return 0
        l = 0
        r = len(nums) - 1
        while l <= r:
            if nums[l] == target:
                return l
            if nums[r] == target:
                return r
            if nums[l] < target:
                l +=1
            if nums[r] > target:
                r -=1
        return l
        