class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) ==1:
            return len(s)
        
        letterSet = set()
        l = 0
        letterSet.add(s[l])
        r = 1
        total = 1
        while r < len(s):
            print(total, s[l], s[r])
            if s[r] not in letterSet:
                letterSet.add(s[r])
                total = max(len(letterSet), total)
                r+=1
            else:
                l += 1
                r = l+1
                letterSet.clear()
                letterSet.add(s[l])
        return total
                