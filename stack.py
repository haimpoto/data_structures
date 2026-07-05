class Stack:
    def __init__(self):
        self.list = []

    def is_empty(self) -> bool:
        return not self.list

    def peek(self):
        if self.is_empty():
            return None
        return self.list[-1]

    def push(self, value) -> None:
        self.list.append(value)

    def pop(self):
        return self.list.pop()

def print_stack(stack: Stack) -> None:
    new_stack = Stack()
    while not stack.is_empty():
        new_stack.push(stack.pop())
        print(new_stack.peek)
    while not new_stack.is_empty():
        stack.push(new_stack.pop())

def get_sum_stack(stack: Stack) -> int:
    sum_of_all = 0
    new_stack = Stack()
    while not stack.is_empty():
        new_stack.push(stack.pop())
        sum_of_all += new_stack.peek
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    return sum_of_all

def get_big_num(stack: Stack) -> int:
    big_num = stack.peek()
    new_stack = Stack()
    while not stack.is_empty():
        new_stack.push(stack.pop())
        if new_stack.peek > big_num:
            big_num = new_stack.peek()
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    return big_num

def is_even(stack: Stack) -> bool:
    counter = 0
    new_stack = Stack()
    while not stack.is_empty():
        new_stack.push(stack.pop())
        counter += 1
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    return counter % 2 == 0

def count(stack: Stack, value) -> int:
    counter = 0
    new_stack = Stack()
    while not stack.is_empty():
        new_stack.push(stack.pop())
        if new_stack.peek == value:
            counter += 1
    while not new_stack.is_empty():
        stack.push(new_stack.pop())
    return counter