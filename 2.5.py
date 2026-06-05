import time
import random


def bubble_sort(arr):
    n = len(arr)
    sorted_arr = list(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        if not swapped:
            break
    return sorted_arr


def complexity_analyzer(sort_func, sizes):
    results = []

    for size in sizes:
        test_arr = [random.randint(1, 10000) for _ in range(size)]

        start_time = time.perf_counter()
        sort_func(test_arr)
        end_time = time.perf_counter()

        exec_time = end_time - start_time
        results.append((size, exec_time))

    print(f"Аналіз складності {sort_func.__name__}:")

    max_time = max(res[1] for res in results) if results else 1

    for size, exec_time in results:
        bar_length = int((exec_time / max_time) * 20) if max_time > 0 else 0
        bar = "■" * bar_length
        print(f"Розмір {size}: {exec_time:.4f} сек  {bar}")

    if len(results) >= 2:
        ratio = results[-1][1] / results[0][1] if results[0][1] > 0 else 1
        size_ratio = results[-1][0] / results[0][0]

        if ratio > (size_ratio ** 1.5):
            complexity = "O(n²)"
        elif ratio > (size_ratio * 0.9):
            complexity = "O(n log n) або O(n)"
        else:
            complexity = "O(1)"
    else:
        complexity = "Недостатньо даних"

    print(f"Приблизна складність: {complexity}")


if __name__ == "__main__":
    input_sizes = [100, 200, 400]
    complexity_analyzer(bubble_sort, input_sizes)