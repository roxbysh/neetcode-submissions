class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        small, large = min(len(text1),len(text2)), max(len(text1),len(text2))
        smallS = text1 if small == len(text1) else text2
        largeS = text2 if large == len(text2) else text1
        dp = [[0] * (large +1) for _ in range(small +1)]
        print(smallS, largeS)
        usedi = set()
        usedj = set()
        for i in range(small-1,-1,-1):
            for j in range(large-1,-1,-1):
                if smallS[i] == largeS[j]:
                    dp[i][j] =  dp[i+1][j+1] +1
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        for i in dp:
            print(i)
        return dp[0][0]