class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        numMap = {}
        for i, v in enumerate(numbers):
            complement = target - v
            if complement in numMap:
                complementIndex = int(numMap.get(complement))
                return [complementIndex+1, i+1]
            numMap[v] = i
        
        return [0, 1]