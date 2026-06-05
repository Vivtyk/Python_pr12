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


def queue_with_timeout(customers: list, service_time: int) -> tuple:
    customer_queue = Queue()
    for customer in customers:
        customer_queue.enqueue(customer)

    served = 0
    lost = 0
    current_time = 0

    while not customer_queue.is_empty():
        arrival_time, max_wait = customer_queue.dequeue()

        if current_time < arrival_time:
            current_time = arrival_time

        wait_time = current_time - arrival_time

        if wait_time > max_wait:
            lost += 1
        else:
            served += 1
            current_time += service_time

    return (served, lost)
test_cases = [
        {"customers": [(0, 5), (2, 3), (4, 2)], "service_time": 2},
        {"customers": [(0, 10), (1, 10), (2, 10)], "service_time": 3},
        {"customers": [(0, 1), (0, 5), (1, 1)], "service_time": 2}
    ]

for case in test_cases:
        served, lost = queue_with_timeout(case["customers"], case["service_time"])
        print(
            f'Вхід: customers={case["customers"]}, service_time={case["service_time"]} → Вихід: (обслужено: {served}, втрачено: {lost})')