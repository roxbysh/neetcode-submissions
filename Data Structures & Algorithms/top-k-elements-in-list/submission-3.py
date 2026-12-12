class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        maxVal = 0
        for i in nums:
            freqMap[i] = freqMap.get(i, 0) + 1
            maxVal = max(freqMap.get(i), maxVal)
        bucket = [[]for _ in range(len(nums) + 1)]
        for item, freq  in freqMap.items():
            bucket[freq].append(item)
        print(bucket)
        res = []
        count =0
        for i in range(len(bucket)-1,-1,-1):
            for j in bucket[i]:
                res.append(j)
                count += 1
                if(count >= k):
                    return res
        return res
        
        