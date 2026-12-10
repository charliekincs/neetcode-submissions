class MedianFinder:

    def __init__(self):
        self.upper = []
        self.lower = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush_max(self.lower, num)
        popped = heapq.heappop_max(self.lower)
        heapq.heappush(self.upper, popped)

        if len(self.upper) - len(self.lower) == 2:
            popped = heapq.heappop(self.upper)
            heapq.heappush_max(self.lower, popped)

        

    def findMedian(self) -> float:
        if not self.lower:
            return self.upper[0]
        
        if (len(self.upper) + len(self.lower)) % 2 == 0:
            return (self.upper[0] + self.lower[0]) / 2
        return self.upper[0]

        