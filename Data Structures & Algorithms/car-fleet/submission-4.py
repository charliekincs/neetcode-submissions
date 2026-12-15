class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        grouped = sorted([(position[i], speed[i]) for i in range(len(position))], reverse=True)

        fleets = len(position)
        prev = (target - grouped[0][0]) / grouped[0][1]
        for i in range(1, len(grouped)):
            pos, s = grouped[i]
            distance = target - pos
            finish_time = distance / s
            if finish_time <= prev:
                fleets -= 1
            prev = max(prev, finish_time)
        return fleets
