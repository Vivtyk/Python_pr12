def sort_even_numbers(numbers: list) -> list:
    even_numbers = [num for num in numbers if num % 2 == 0]
    n = len(even_numbers)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if even_numbers[j] < even_numbers[min_idx]:
                min_idx = j
        even_numbers[i], even_numbers[min_idx] = even_numbers[min_idx], even_numbers[i]
    return even_numbers

test_cases = [
        [5, 2, 8, 1, 9, 4],
        [3, 7, 1],
        [10, 2, 6, 4]
    ]
for case in test_cases:
        result = sort_even_numbers(case)
        print(f'Вхід: {case} → Вихід: {result}')