def insertion_sort(sub_arr):
    for i in range(1, len(sub_arr)):
        key = sub_arr[i]
        j = i - 1
        while j >= 0 and sub_arr[j] > key:
            sub_arr[j + 1] = sub_arr[j]
            j -= 1
        sub_arr[j + 1] = key
    return sub_arr


def selection_sort(sub_arr):
    n = len(sub_arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if sub_arr[j] < sub_arr[min_idx]:
                min_idx = j
        sub_arr[i], sub_arr[min_idx] = sub_arr[min_idx], sub_arr[i]
    return sub_arr


def hybrid_sort(arr: list, threshold=10) -> list:
    if not arr:
        return []

    chunks = []
    for i in range(0, len(arr), threshold):
        chunk = arr[i:i + threshold]
        if len(chunk) <= threshold:
            sorted_chunk = insertion_sort(chunk)
        else:
            sorted_chunk = selection_sort(chunk)
        chunks.extend(sorted_chunk)

    return insertion_sort(chunks)


test_cases = [
        {"arr": [9, 7, 5, 11, 12, 2, 14, 3, 10, 6], "threshold": 4},
        {"arr": [3, 1, 4, 1, 5, 9, 2, 6], "threshold": 3},
        {"arr": [10, 9, 8, 7], "threshold": 5}
    ]
for case in test_cases:
        result = hybrid_sort(case["arr"], case["threshold"])
        print(f'Вхід: {case["arr"]}, threshold={case["threshold"]} → Вихід: {result}')