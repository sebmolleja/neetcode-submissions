class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        values = self.time_map[key]
        timestamp_prev = ""
        l, r = 0, len(values) - 1

        while l <= r:
            mid = (l + r) // 2

            if values[mid][1] <= timestamp:
                timestamp_prev = values[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        
        return timestamp_prev
        
