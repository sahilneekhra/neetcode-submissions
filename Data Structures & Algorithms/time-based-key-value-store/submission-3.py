class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []

        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.data:
            return ""

        val_with_time = self.data[key]

        l = 0
        r = len(val_with_time) - 1
        ans = ""

        while l <= r:
            mid = (l + r) // 2

            if val_with_time[mid][0] <= timestamp:
                ans = val_with_time[mid][1]
                l = mid + 1
            else:
                r = mid - 1

        return ans