class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        result, count = 0, 0
        for i in nums:
            if count == 0:
                result = i;
            count += (1 if i == result else -1)
            
        return result;