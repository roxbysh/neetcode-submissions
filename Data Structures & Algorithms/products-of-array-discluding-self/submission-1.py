class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))
        pre = 1
        for i,v in enumerate(nums):
            res[i] = pre
            pre *= nums[i]
        print(res)
        post = 1
        for i in range(len(res) - 1, -1, -1):
            res[i] *= post
            post *= nums[i]
        print(res)
        return res