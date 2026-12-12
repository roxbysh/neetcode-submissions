class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        edgeMap = {i:[] for i in range(n)}
        for edge1, edge2 in edges:
            edgeMap[edge1].append(edge2)
            edgeMap[edge2].append(edge1)
        
        visited = set()
        def dfs(node, parent):
            visited.add(node)
            for i in edgeMap[node]:
                if i == parent:
                    continue
                if i not in visited:
                    dfs(i, node)
            return
        ultraAwesomeSolutionSet = set()
        solution = 0
        for i in range(n):
            if i not in visited:
                dfs(i,-1)
                solution+=1
            
        return solution