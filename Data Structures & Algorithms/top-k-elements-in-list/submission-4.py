class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        bucket = [[]for _ in range(len(nums) + 1)]
        for i in nums:
            freqMap[i] = freqMap.get(i, 0) + 1
        for item, freq  in freqMap.items():
            bucket[freq].append(item)
        res = []
        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                res.append(j)
                if(len(res) >= k):
                    return res
        return res
        
        