class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        lastFoundHeight = 0
        minArr = []
        maxHeight = 0
        for i,v in enumerate(height):
            minArr.append(maxHeight)
            maxHeight = max(maxHeight, height[i])
        maxHeight =0
        maxArr = [0] * len(height)
        for i in range(len(height) - 1, -1, -1):
            maxArr[i] = maxHeight
            maxHeight = max(maxHeight, height[i])
        minLR = []
        for i, v in enumerate(minArr):
            minLR.append(min(v,maxArr[i]))
        print(minArr)
        print(maxArr)
        print(minLR)
        total = 0
        for i,v in enumerate(height):
            total+= 0 if minLR[i] - v < 0 else minLR[i] - v
        return total
                
            
        
            
            
            
            