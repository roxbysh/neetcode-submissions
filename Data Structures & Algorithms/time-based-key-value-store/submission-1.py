class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        cur = self.store.get(key, None)
        if cur == None:
            self.store[key] = [(timestamp, value)]
        else:
            self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        current = self.store.get(key, None)
        if current == None:
            return ""
        l = 0
        r = len(current) - 1

        while l<=r:
            mid = (l+r)//2
            if current[mid][0] < timestamp:
                l= mid + 1
            elif current[mid][0] > timestamp:
                r = mid - 1
            else:
                return current[mid][1]
        return current[r][1] if r >= 0 else ""
        
