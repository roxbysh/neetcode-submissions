# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res =[]
        queue = deque()
        queue.append(root)
        while queue:
            currentList =[]
            nodeList =[]
            while queue:
                cur = queue.popleft()
                currentList.append(cur.val)
                nodeList.append(cur)
            res.append(currentList)
            for i in nodeList:
                if i.left:
                    queue.append(i.left)
                if i.right:
                    queue.append(i.right)
        return res