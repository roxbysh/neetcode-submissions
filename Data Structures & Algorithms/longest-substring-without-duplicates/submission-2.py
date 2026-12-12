class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) ==1:
            return len(s)
        
        letterSet = set()
        l, r = 0, 0
        total = 0
        while r < len(s):
            if s[r] not in letterSet:
                letterSet.add(s[r])
                r+=1
            else:
                letterSet.remove(s[l])
                l += 1
            total = max(len(letterSet), total)
        return total
                