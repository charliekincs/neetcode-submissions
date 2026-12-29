class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        frequencies = Counter(tasks)
        max_heap = list(frequencies.values())
        heapq.heapify_max(max_heap)

        cooldown = deque() # (available_time, freq)
        time = 0
        while max_heap or cooldown:
            if cooldown and cooldown[0][0] <= time:
                _, freq = cooldown.popleft()
                heapq.heappush_max(max_heap, freq)
            
            if not max_heap and cooldown:
                time = cooldown[0][0]
                continue
            cur_freq = heapq.heappop_max(max_heap)
            if cur_freq > 1:
                cooldown.append((time + n + 1, cur_freq - 1))
            time += 1

        return time
