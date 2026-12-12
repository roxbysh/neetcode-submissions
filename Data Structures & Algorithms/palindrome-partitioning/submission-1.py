class Solution:
    def __init__(self) -> None:
        self.memo = {}
    def partition(self, s: str) -> List[List[str]]:
        
        res = []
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
        if cur in self.memo:
            return self.memo[cur]
        l = 0 
        r = len(cur)-1
        while l < r:
            if cur[l] == cur[r]:
                l+=1
                r-=1
            else:
                self.memo[cur] = False
                return False
        self.memo[cur] = True
        return True