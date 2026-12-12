class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        edgeMap = {i:[] for i in range(n)}

        for pre, suffix in edges:
            edgeMap[pre].append(suffix)
            edgeMap[suffix].append(pre)

        print(edgeMap)

        visited = set()
        def dfs (node, parent):
            visited.add(node)
            for i in edgeMap[node]:
                if i == parent:
                    continue
                if i in visited:
                    return False
                if not dfs(i, node): return False
            return True
        
        return dfs(0, -1) and len(visited) == n