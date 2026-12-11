class MinStack:
    def __init__(self):
        self.x = []
        self.y = []

    def push(self, val: int) -> None:
        self.x.append(val)
        if self.y:
            val = min(val, self.y[-1])
        self.y.append(val)


    def pop(self) -> None:
        self.x.pop()
        self.y.pop()

    def top(self) -> int:
        return self.x[-1]

    def getMin(self) -> int:
        return self.y[-1]
