def bubble_sort_optimized(arr: list) -> tuple:
    sorted_arr = list(arr)
    n = len(sorted_arr)
    iterations = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        if n > 0:
            iterations += 1
        if not swapped:
            break

    return (sorted_arr, iterations)


test_cases = [
        [5, 3, 8, 1, 2],
        [1, 2, 3, 4, 5],
        [4, 3, 2, 1]
    ]
for case in test_cases:
        result = bubble_sort_optimized(case)
        print(f'Вхід: {case} → Вихід: {result}')