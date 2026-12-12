class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        current =[]
        def dfs (total,current,i):
            if total == target:
                res.append(current.copy())
                return
            if i >= len(nums) or total > target:
                return
            
            current.append(nums[i])
            dfs(total + nums[i], current, i)
            current.pop()
            dfs(total, current, i+1)
            
        dfs(0,current,0)
        return res
            