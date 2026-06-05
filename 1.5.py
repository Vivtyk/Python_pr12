class PriorityQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, priority, task_name):
        self.items.append((priority, task_name))

    def dequeue_all_sorted(self):
        self.items.sort(key=lambda x: x[0])
        return [task[1] for task in self.items]

def simple_priority_queue(tasks: list) -> list:
    pq = PriorityQueue()
    for priority, name in tasks:
        pq.enqueue(priority, name)
    return pq.dequeue_all_sorted()


test_cases = [
        [(3, "taskC"), (1, "taskA"), (2, "taskB")],
        [(5, "low"), (1, "high"), (1, "urgent")],
        []
    ]
for case in test_cases:
        result = simple_priority_queue(case)
        print(f'Вхід: {case} → Вихід: {result}')