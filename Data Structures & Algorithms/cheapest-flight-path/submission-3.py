class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        
        adj = {i:[] for i in range(n)}
        for i in flights:
            adj[i[0]].append((i[1],i[2]))

        min_price = [float("inf")] * n
        min_price[src] = 0

        q = deque()
        res = []
        q.append((src, 0))
        jumps = 0
        while q and jumps <= k:
            for _ in range(len(q)):
                cur, cur_cost = q.popleft()
                for nxt, price in adj[cur]:
                    new_cost = cur_cost + price
                    if new_cost < min_price[nxt]:
                        min_price[nxt] = new_cost
                        q.append((nxt,new_cost))
            jumps +=1
        return min_price[dst] if min_price[dst] != float("inf") else -1 