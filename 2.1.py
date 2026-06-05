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


def rpn_calculator(expression: str) -> int:
    stack = Stack()
    tokens = expression.split()

    for token in tokens:
        if token in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.push(a + b)
            elif token == "-":
                stack.push(a - b)
            elif token == "*":
                stack.push(a * b)
            elif token == "/":
                stack.push(int(a / b))
        else:
            stack.push(int(token))

    return stack.pop()
test_cases = [
        "3 4 +",
        "5 1 2 + 4 * + 3 -",
        "10 6 9 3 + -11 * / * 17 + 5 +"
    ]
for case in test_cases:
        result = rpn_calculator(case)
        print(f'Вхід: "{case}" → Вихід: {result}')