class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        buckets = {0:0, 1:0, 2:0}
        for num in nums:
            buckets[num] = buckets.get(num, 0) + 1
        cursor = 0
        for i in buckets:
            count = buckets.get(i,0)
            for j in range(count):
                nums[cursor] = i
                cursor+=1




