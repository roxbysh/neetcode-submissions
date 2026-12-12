class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        counts = []
        counts.append(0)
        counts.append(1) # last + 1
        counts.append(2)

        for i in range(3,46):
                counts.append(counts[i - 1]+counts[i-2])
        return counts[n]
            
            
            
        