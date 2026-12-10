class Solution:
    def reorganizeString(self, s: str) -> str:
        freqs = {}
        for ch in s:
            freqs[ch] = 1 + freqs.get(ch, 0)
        
        heap = [(freq, ch) for ch, freq in freqs.items()]
        heapq.heapify_max(heap)
        res = []
        while heap:
            freq, ch = heapq.heappop_max(heap)

            res.append(ch)
            if not heap:
                return ''.join(res) if len(res) == len(s) else ''
            second_freq, second_ch = heapq.heappop_max(heap)
            res.append(second_ch)
            if second_freq > 1:
                heapq.heappush_max(heap, (second_freq - 1, second_ch))
            if freq > 1:
                heapq.heappush_max(heap, (freq - 1, ch))
        return ''.join(res)
