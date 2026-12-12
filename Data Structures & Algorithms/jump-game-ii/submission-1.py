class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return 0
        jumps = 0
        maxDist = 0
        jumpEnd = 0

        for i in range(0, len(nums)):
            
            maxDist = max(maxDist,nums[i]+i)

            if jumpEnd == i:
                jumps+=1
                jumpEnd = maxDist

            if jumpEnd >= len(nums) -1:
                return jumps
        return jumps
            