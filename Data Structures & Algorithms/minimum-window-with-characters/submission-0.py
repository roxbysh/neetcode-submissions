class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        needCount , haveCount = {},{}
        for c in t:
            needCount[c] = needCount.get(c, 0)+1 

        l = 0
        r = 0
        have,need=0,len(needCount)
        result = (0,0)
        resLen = float("infinity")

        for r in range(len(s)):
            c = s[r]
            haveCount[c] = 1 + haveCount.get(c, 0)

            if c in needCount and haveCount[c] == needCount[c]:
                have+=1

            while need == have:
                if (r - l + 1) < resLen:
                    result = (l,r)
                    resLen = (r - l + 1)
                haveCount[s[l]] -= 1 
                if s[l] in needCount and haveCount[s[l]] < needCount[s[l]]:
                    have-=1
                l+=1
        print(result)
        return s[result[0]:result[1]+1] if resLen != float("infinity") else ""
                
                
            
            
                

            
            