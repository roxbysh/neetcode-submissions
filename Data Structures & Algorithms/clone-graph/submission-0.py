"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones = {node: Node(node.val)}

        queue = deque([node])

        while queue:
            cur = queue.popleft()

            # Iterate through the neighbors of the ORIGINAL node
            for neighbor in cur.neighbors:
                if neighbor not in clones:
                    # 1. If we haven't seen this neighbor, clone it and add to queue
                    clones[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                
                # 2. Add the CLONED neighbor to the CLONED current node
                clones[cur].neighbors.append(clones[neighbor])

        return clones[node]
            
            