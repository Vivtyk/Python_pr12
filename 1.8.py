def binary_search_steps(arr: list, target) -> tuple:
    steps = []
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        steps.append(mid)

        if arr[mid] == target:
            return (steps, mid)
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return (steps, -1)
test_cases = [
        {"arr": [1, 3, 5, 7, 9, 11], "target": 7},
        {"arr": [2, 4, 6, 8, 10], "target": 5},
        {"arr": [10, 20, 30], "target": 10}
    ]
for case in test_cases:
        result = binary_search_steps(case["arr"], case["target"])
        print(f'Вхід: arr={case["arr"]}, target={case["target"]} → Вихід: {result}')