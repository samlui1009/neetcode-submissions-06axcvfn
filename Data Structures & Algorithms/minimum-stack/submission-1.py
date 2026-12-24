class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []
        
    def push(self, val: int) -> None:
        # All values should be pushed onto the normal stack structure, regardless
        self.stack.append(val)
        
        # Edge Case #1: If the min stack is empty 
        if (len(self.min_stack) == 0):
            self.min_stack.append(val)
        elif (len(self.min_stack) > 0 and self.min_stack[-1] >= val):
            self.min_stack.append(val)

    def pop(self) -> None:
        # We should always pop the original stack 
        if (self.stack[-1] == self.min_stack[-1]):
            self.stack.pop()
            self.min_stack.pop()
        else:
            self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
        
