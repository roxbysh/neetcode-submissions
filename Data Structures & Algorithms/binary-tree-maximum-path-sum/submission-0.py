# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        res = [root.val]
        def dfs(root):
            if not root:
                return 0
            leftmax = dfs(root.left)
            rightmax = dfs(root.right)

            leftmax = max(leftmax, 0)
            rightmax = max(rightmax,0)

            res[0] = max(res[0], root.val+ leftmax+rightmax)
            return root.val + max(leftmax,rightmax)
        dfs(root)
        return res[0]
            

        # while stack:
        #     cur = stack.pop()
        #     if not cur: continue
        #     print(cur.val)
        #     if len(solutions) > 0:
        #         curTotal = max(solutions[len(solutions)-1]+cur.val, cur.val)
        #         solutions.append(curTotal)
        #     else: solutions.append(cur.val)
        #     stack.append(cur.left)
        #     stack.append(cur.right)
        print(solutions)
        return max(solutions)
            

            
