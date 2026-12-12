class Solution {
    public int search(int[] nums, int target) {
        int left =0;
        int right = nums.length -1;
        int median;
        while(left<=right)
        {
            median = (right - left)/2 + left; // l=
            if(nums[median] == target) return median;
            if(nums[median] < target){
                left=median+1; // l=3
            }
            else if(nums[median] >target)
            {
                right = median -1;
            }

        }
        return -1;
    }
}
