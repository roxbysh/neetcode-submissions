class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for i in strs:
            charCount = [0] * 26
            for c in i:
                charCount[ord(c) - ord("a")] += 1

            res[tuple(charCount)].append(i)

        return list(res.values())