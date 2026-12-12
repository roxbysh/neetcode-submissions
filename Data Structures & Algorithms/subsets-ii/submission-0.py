class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        nums.sort()

        def buildSubSets(cur, idx):
            if cur not in res:
                res.append(cur[:])
            
            for i in range(idx, len(nums)):
                if i > idx and nums[i] == nums[i-1]:
                    continue
                cur.append(nums[i])
                buildSubSets(cur, i + 1)
                cur.pop()
        buildSubSets([], 0)
        return res

            