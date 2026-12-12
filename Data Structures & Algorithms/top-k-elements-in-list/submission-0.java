class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        HashMap<Integer, Integer> freqMap = new HashMap<>();
        for(int i = 0; i < nums.length; i++)
        {
            freqMap.put(nums[i], freqMap.getOrDefault(nums[i], 0)+1);
        }
        List<Integer>[] buckets = new List[nums.length + 1];

        System.out.println(freqMap.size());
        for(Integer i: freqMap.keySet())
        {
            Integer frequency = freqMap.get(i);
            if (buckets[frequency] == null) {
                buckets[frequency] = new ArrayList<>();
            }
            buckets[frequency].add(i);
        }

        // 3. Collect the top K: Iterate from the highest frequency (end of array) down
        int[] result = new int[k];
        int index = 0;
        for (int i = buckets.length - 1; i >= 0 && index < k; i--) {
            if (buckets[i] != null) {
                for (int num : buckets[i]) {
                    result[index++] = num;
                    if (index == k) return result;
                }
            }
        }

        return result;
    }
}
