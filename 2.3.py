def multi_criteria_sort(students: list) -> list:
    return sorted(students, key=lambda x: (-x["grade"], -x["attendance"], x["name"]))

test_cases = [
        [
            {"name": "Alice", "grade": 85, "attendance": 90},
            {"name": "Bob", "grade": 85, "attendance": 95},
            {"name": "Charlie", "grade": 90, "attendance": 80}
        ],
        [
            {"name": "Anna", "grade": 75, "attendance": 100},
            {"name": "David", "grade": 80, "attendance": 85}
        ]
    ]

for case in test_cases:
        result = multi_criteria_sort(case)
        print("Вхід:")
        print(case)
        print("Вихід:")
        print(result)
        print("-" * 20)