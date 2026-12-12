class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        

        stack = []
        maxarea = 0
        for i, v in enumerate(heights):
            start = i
            while stack and v < stack[-1][1]:
                index, height = stack.pop()
                maxarea = max((i - index) * height, maxarea)
                start = index
            stack.append((start, v))

        n = len(heights)
        for i, h in stack:
            maxarea = max(maxarea, h *(n-i))
        return maxarea