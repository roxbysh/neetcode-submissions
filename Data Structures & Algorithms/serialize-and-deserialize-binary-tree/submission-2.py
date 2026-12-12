# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        q = deque() 
        res =[]
        q.append(root)
        while q:
            cur = q.popleft()
            if cur:
                res.append(str(cur.val))
                q.append(cur.left)
                q.append(cur.right)
            else: 
                res.append("n")
        return ",".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        print(data)
        nodes = data.split(",")
        root = TreeNode(int(nodes[0]))

        q = collections.deque([root])
        i = 1

        while q:
            cur = q.popleft()
            if nodes[i] != "n":
                cur.left = TreeNode(int(nodes[i]))
                q.append(cur.left)
            i+=1
            if nodes[i] != "n":
                cur.right = TreeNode(int(nodes[i]))
                q.append(cur.right)
            i+=1

        return root
