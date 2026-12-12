class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []
        print(self.isPalindrome("aa"))
        def palinSubArr(cur, i):
            if i == len(s):
                res.append(cur.copy())
                return
            for j in range(i, len(s)):
                if self.isPalindrome(s[i:j+1]):
                    cur.append(s[i:j+1])
                    palinSubArr(cur, j+1)
                    cur.pop()
            
        palinSubArr([], 0)
        return res
        
    def isPalindrome(self, cur):
        l = 0 
        r = len(cur)-1
        while l < r:
            if cur[l] == cur[r]:
                l+=1
                r-=1
            else:
                return False
        return True