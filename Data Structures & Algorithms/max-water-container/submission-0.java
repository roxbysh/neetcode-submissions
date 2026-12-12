class Solution {
    public int maxArea(int[] heights) {
        int maxVol = 0;
        int l = 0;
        int r = heights.length -1;
        while(l < r){
            maxVol = Math.max(maxVol, Math.min(heights[l], heights[r])*(r-l));
            if(heights[l] < heights[r])
                l++;
            else
                r--;
        }
        return maxVol;
    }
}
