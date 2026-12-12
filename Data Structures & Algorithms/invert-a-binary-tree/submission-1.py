# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        newRoot = root
        self.invertTreeHelper(root)
        return newRoot
        
    def invertTreeHelper(self, root):
        if not root:
            return
        if root.right and not root.left:
            temp = root.right
            root.right = None
            root.left = temp
        elif root.left and not root.right:
            temp = root.left
            root.left = None
            root.right = temp
        else:
            temp = root.left
            root.left = root.right
            root.right = temp
        self.invertTreeHelper(root.right)
        self.invertTreeHelper(root.left)
             