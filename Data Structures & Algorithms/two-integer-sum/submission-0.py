class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = defaultdict(int)
        for index, val in enumerate(nums):
            complement = target - val
            if complement in numMap:
                return [numMap[complement], index]
            numMap[val] = index
        return []