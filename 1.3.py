class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

def process_requests(requests: list) -> list:
    queue = Queue()
    for req in requests:
        queue.enqueue(req)
    processed = []
    while not queue.is_empty():
        processed.append(queue.dequeue())
    return processed

test_cases = [
        ["заявка1", "заявка2", "заявка3"],
        [],
        ["task_A", "task_B"]
    ]
for case in test_cases:
        result = process_requests(case)
        print(f'Вхід: {case} → Вихід: {result}')