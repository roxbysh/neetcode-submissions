class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freqMap = {}
        freqMap2 = {}
        for c in s:
            freqMap[c] = freqMap.get(c, 0) + 1
        for c in t:
            freqMap2[c] = freqMap2.get(c, 0) + 1
        
        for c in freqMap:
            if freqMap2.get(c) != freqMap.get(c):
                return False
        
        return True