
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        queue = []
        heapq.heappush(queue, (0,k))
        visited = set()
        max_time = 0
        while queue:
            time, node = heapq.heappop(queue)

            if node in visited:
                continue

            visited.add(node)
            max_time = max(max_time, time)

            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(queue, (time + weight, neighbor))

        return max_time if len(visited) == n else -1
