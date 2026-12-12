class Solution:
    def findMin(self, nums: List[int]) -> int:
        minNumber = float("infinity")
        l = 0
        r = len(nums) -1

        while l <= r:
            if nums[l] < nums[r]:
                return min(minNumber, nums[l])

            m = (r+l)//2
            minNumber = min(minNumber, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m -1
        return minNumber
                 