class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        compSet={}
        for i,v in enumerate(nums):
            if v in compSet:
                return [compSet[v], i]
            compSet[target - v] = i
        return []

        
            