def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None

    # Перевірка на порожній масив
    if len(arr) == 0:
        return (0, None)

    # Якщо target більший за всі елементи
    if target > arr[-1]:
        return (1, None)

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] == target:
            # Знайшли точне значення - воно і є верхньою межею
            return (iterations, arr[mid])
        elif arr[mid] < target:
            left = mid + 1
        else:
            # arr[mid] > target - це кандидат на верхню межу
            upper_bound = arr[mid]
            right = mid - 1

    return (iterations, upper_bound)


if __name__ == "__main__":
    # Тестуємо двійковий пошук
    arr = [0.1, 0.5, 1.2, 2.3, 3.5, 4.8, 5.9, 7.0, 8.5, 9.9]

    print(f"Масив: {arr}")
    print("-" * 50)

    # Тест 1: шукаємо існуюче значення
    result = binary_search(arr, 3.5)
    print(f"Пошук 3.5: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 2: шукаємо значення між елементами
    result = binary_search(arr, 3.0)
    print(f"Пошук 3.0: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 3: шукаємо значення менше мінімального
    result = binary_search(arr, 0.05)
    print(f"Пошук 0.05: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 4: шукаємо значення більше максимального
    result = binary_search(arr, 10.5)
    print(f"Пошук 10.5: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 5: шукаємо значення між 4.8 та 5.9
    result = binary_search(arr, 5.0)
    print(f"Пошук 5.0: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 6: шукаємо перший елемент
    result = binary_search(arr, 0.1)
    print(f"Пошук 0.1: ітерацій={result[0]}, верхня межа={result[1]}")

    # Тест 7: шукаємо останній елемент
    result = binary_search(arr, 9.9)
    print(f"Пошук 9.9: ітерацій={result[0]}, верхня межа={result[1]}")
