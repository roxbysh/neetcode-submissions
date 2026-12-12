# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.maxDepthHelper(root, 0)
    def maxDepthHelper(self,root ,count) -> int:
        if not root:
            return count
        countleft = self.maxDepthHelper(root.left,count)+1
        countright = self.maxDepthHelper(root.right,count)+1
        return max(countright, countleft)