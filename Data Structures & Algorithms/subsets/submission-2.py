class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        cur = []
        res = []
        res = self.subsetHelper(nums, 0, cur, res)
        return res
    def subsetHelper(self, nums, index, cur, res):
        if index >= len(nums):
            res.append(cur.copy())
            return 
        cur.append(nums[index])
        self.subsetHelper(nums, index+1, cur, res)
        cur.pop()
        self.subsetHelper(nums, index+1, cur ,res)
        return res