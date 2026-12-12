class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        if nums[l] < nums[r]:
            while l <= r:
                m = (r+l)//2 
                if nums[m] > target:
                    r= m-1
                elif nums[m] < target:
                    l = m+1
                else:
                    return m
            
        else:
            while l <= r:
                m = (r+l)//2 
                if target == nums[m]:
                    return m
                
                #left portion of the array
                if nums[m] >= nums[l]:
                    if nums[m] < target or target < nums[l]:
                        l = m +1
                    else:
                        r = m -1
                else:
                    if target < nums[m] or target > nums[r]:
                        r = m - 1
                    elif target > nums[m]:
                        l = m + 1
                    
        return -1
        
