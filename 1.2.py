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

def is_palindrome(text: str) -> bool:
    cleaned = "".join(text.split()).lower()
    length = len(cleaned)
    stack = Stack()
    for i in range(length // 2):
        stack.push(cleaned[i])
    start_second_half = length // 2 if length % 2 == 0 else (length // 2) + 1
    for i in range(start_second_half, length):
        if stack.pop() != cleaned[i]:
            return False
    return True
test_cases = [
"А роза упала на лапу Азора",
"hello",
"Racecar",
"Python"
 ]
for case in test_cases:
        result = is_palindrome(case)
        print(f'Вхід: "{case}" → Вихід: {result}')