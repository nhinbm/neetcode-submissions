class MovingAverage:

    def __init__(self, size: int):
        self.size = size
        self.arr = []
        self.total = 0
        self.head = 0

    def next(self, val: int) -> float:
        self.arr.append(val)
        self.total += val

        if len(self.arr) > self.size:
            self.total -= self.arr[self.head]
            self.head += 1
        
        return self.total / (len(self.arr) - self.head)
        


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
