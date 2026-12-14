class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        minimum = self.getMin()
        if len(self.stack)>0 and val> minimum:
                self.stack.append((val,minimum))
        else:
            self.stack.append((val,val))

    def pop(self) -> None:
        if len(self.stack)>0:
            self.stack.pop(-1)
        
    def top(self) -> int:
        if len(self.stack)>0:
            return self.stack[-1][0]

    def getMin(self) -> int:
        if len(self.stack)>0:
            return self.stack[-1][1]