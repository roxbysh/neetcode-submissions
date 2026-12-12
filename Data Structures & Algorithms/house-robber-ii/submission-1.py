class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        rob1, rob2 = self.helper(nums[1:]), self.helper(nums[:-1])
        return max(rob1,rob2)
    def helper(self, nums):
        rob1, rob2 = 0, 0
        solutionMap ={}
        for num in nums:
            newRob = max(rob1+num, rob2)
            rob1 = rob2
            rob2 = newRob

        return rob2