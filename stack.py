class Stack:
    def __init__(self):
        self.list = []

    def is_empty(self):
        return not self.list

    def peek(self):
        if self.is_empty():
            return None
        return self.list[-1]

    def push(self, value):
        self.list.append(value)

    def pop(self):
        self.list.pop()
    