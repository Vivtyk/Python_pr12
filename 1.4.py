class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0

def stack_size(stack: Stack) -> int:
    temp_stack = Stack()
    count = 0
    while not stack.is_empty():
        item = stack.pop()
        temp_stack.push(item)
        count += 1
    while not temp_stack.is_empty():
        stack.push(temp_stack.pop())
    return count


test_cases = [
        [1, 2, 3, 4, 5],
        [],
        ["a", "b", "c"]
    ]
for case in test_cases:
        s = Stack()
        for element in case:
            s.push(element)
        size = stack_size(s)
        print(f'Вхід: {case} → Вихід: {size}')