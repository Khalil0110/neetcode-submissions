class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
            if len(self.stack)>0 and val> self.getMin():
                self.stack.append((val,self.getMin()))
            elif len(self.stack)>0 and val> self.getMin():
                self.stack.append((val,self.getMin()))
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