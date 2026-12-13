class TimeMap:

    def __init__(self):
        self.map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map.keys():
            self.map[key]={}
            self.map[key][timestamp]=value
        else:
            self.map[key][timestamp]=value

    def get(self, key: str, timestamp: int) -> str:
        key_tv = self.map.get(key)
        t=timestamp
        if not key_tv:
            return ""
        else:
            while t>-1:
                if key_tv.get(t,-1)==-1:
                    t-=1
                else:
                    break
            return key_tv.get(t) if t>-1 else ""