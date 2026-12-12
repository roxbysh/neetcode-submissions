class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        containsSet = set()
        for n in nums:
            if n in containsSet:
                return True
            else :
                containsSet.add(n)
        
        return False
            
