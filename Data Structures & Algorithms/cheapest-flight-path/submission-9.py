class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for s, d, p in flights:
            adj[s].append((d, p))
        
        heap = [(0, 0, src)]
        dist = [float('inf')] * n

        while heap:
            cur_price, cur_stops, cur = heapq.heappop(heap)

            if cur == dst:
                return cur_price
            
            if cur_stops == k + 1 or cur_stops >= dist[cur]:
                continue
            dist[cur] = cur_stops
            for nei, nei_price in adj[cur]:
                heapq.heappush(heap, (cur_price + nei_price, cur_stops + 1, nei))
        
        return -1
