class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for i in strs:
            sort = "".join(sorted(i))
            if sort in groups:
                groups[sort].append(i)
            else:
                groups[sort] = [i]
        
        res = []
        for key in groups:
            res.append(groups[key])
        return res 