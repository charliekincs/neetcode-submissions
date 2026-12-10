class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap = [(a, 'a'), (b, 'b'), (c, 'c')]
        heapq.heapify_max(heap)
    
        res = []
        while heap:
            count, char = heapq.heappop_max(heap)
            if len(res) > 1 and res[-1] == res[-2] == char:
                if not heap:
                    break
                new_count, new_char = heapq.heappop_max(heap)
                if new_count == 0:
                    continue
                res.append(new_char)
                if new_count > 1:
                    heapq.heappush_max(heap, (new_count - 1, new_char))
                heapq.heappush_max(heap, (count, char))
            else:
                if count == 0:
                    continue
                res.append(char)
                if count > 1:
                    heapq.heappush_max(heap, (count - 1, char))

        return ''.join(res)
