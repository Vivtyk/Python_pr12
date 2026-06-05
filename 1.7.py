def linear_search_count(arr: list, target) -> tuple:
    comparisons = 0
    for i in range(len(arr)):
        comparisons += 1
        if arr[i] == target:
            return (i, comparisons)
    return (-1, comparisons)

test_cases = [
        {"arr": [10, 20, 30, 40, 50], "target": 30},
        {"arr": [5, 15, 25], "target": 10},
        {"arr": [], "target": 5}
    ]
for case in test_cases:
        result = linear_search_count(case["arr"], case["target"])
        print(f'Вхід: arr={case["arr"]}, target={case["target"]} → Вихід: {result}')