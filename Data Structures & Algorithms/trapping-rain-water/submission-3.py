class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        lastupdate = 0
        while l < r:
            update = min(maxL,maxR) - height[lastupdate]
            print(update)
            total += 0 if update < 0 else update
            if maxL < maxR:
                l += 1
                lastupdate = l
                maxL = max(maxL, height[l])
            else:
                r -= 1
                lastupdate = r
                maxR = max(maxR, height[r])
        return total
                
            
        
            
            
            
            