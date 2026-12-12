class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = [0 for _ in range(26)]
        for char in s:
            counts[ord(char) - ord('a')]+=1
        print(counts)
        for char in t:
            if counts[ord(char)-ord('a')] > 0:
                counts[ord(char)-ord('a')] -=1
            else:
                return False
        for i in counts:
            if i > 0:
                return False
        return True
