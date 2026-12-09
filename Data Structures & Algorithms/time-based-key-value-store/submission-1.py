class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((value, timestamp))
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_map:
            return ''
        
        vals = self.time_map[key]
        if not vals:
            return ''
        earliest_val, earliest_timestamp = vals[0]
        if earliest_timestamp > timestamp:
            return ''
        
        l, r = 0, len(vals) - 1
        while l <= r:
            mid = (l + r) // 2

            candidate = vals[mid][1]
            # print(vals)
            if candidate <= timestamp and (mid == len(vals) - 1 or vals[mid + 1][1] > timestamp):
                return vals[mid][0]
            
            if timestamp > candidate:
                l = mid + 1
            else:
                r = mid - 1
        
        return ''


    
        
        
