class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        current = strs[0]
        for i in range(1, len(strs)):
            if strs[i] == "":
                return ""
            for c in range(min(len(current), len(strs[i]))):
                if strs[i][c] != current[c]:
                    current = current[0:c]
                    break
            if len(current) > len(strs[i]):
                current = strs[i]
        return current