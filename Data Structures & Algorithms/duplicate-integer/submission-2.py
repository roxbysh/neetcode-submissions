class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        current = set()
        for i in nums:
            if i not in current:
                current.add(i)
            else:
                return True
        return False