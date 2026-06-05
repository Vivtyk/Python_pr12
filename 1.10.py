def find_min_max(arr: list) -> tuple:
    if not arr:
        return (None, None)

    min_val = arr[0]
    max_val = arr[0]

    for i in range(1, len(arr)):
        if arr[i] < min_val:
            min_val = arr[i]
        elif arr[i] > max_val:
            max_val = arr[i]

    return (min_val, max_val)

test_cases = [
        [7, 2, 9, 1, 5],
        [-5, -10, -3, -1],
        [42]
    ]
for case in test_cases:
        result = find_min_max(case)
        print(f'Вхід: {case} → Вихід: {result}')