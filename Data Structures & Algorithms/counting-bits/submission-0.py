class Solution:
    def countBits(self, n: int) -> List[int]:
        res =[]
        for i in range(0, n+1):
            bn = bin(i)
            count = 0
            for c in bn:
                if c == '1':
                    count+=1
            res.append(count)
        return res