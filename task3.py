import timeit


# Алгоритм Боєра-Мура
def build_shift_table(pattern):
    """Створює таблицю зсувів для алгоритму Боєра-Мура."""
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore(text, pattern):
    """Алгоритм пошуку підрядка Боєра-Мура."""
    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


# Алгоритм Кнута-Морріса-Пратта
def compute_lps(pattern):
    """Обчислює масив найдовших префікс-суфіксів."""
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp(text, pattern):
    """Алгоритм пошуку підрядка Кнута-Морріса-Пратта."""
    lps = compute_lps(pattern)
    i = 0  # індекс для тексту
    j = 0  # індекс для патерну

    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j

        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


# Алгоритм Рабіна-Карпа
def rabin_karp(text, pattern, d=256, q=101):
    """Алгоритм пошуку підрядка Рабіна-Карпа."""
    n = len(text)
    m = len(pattern)
    h = pow(d, m - 1) % q
    p = 0  # хеш патерну
    t = 0  # хеш поточного вікна тексту

    if m > n:
        return -1

    # Обчислення хешу патерну та першого вікна тексту
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    # Пошук
    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t += q

    return -1


def read_file(filepath):
    """Читає файл та повертає його вміст."""
    encodings = ['utf-8', 'cp1251', 'latin-1']
    for encoding in encodings:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                return f.read()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
    return None


def measure_time(func, text, pattern, number=10):
    """Вимірює час виконання функції."""
    timer = timeit.Timer(lambda: func(text, pattern))
    return timer.timeit(number=number) / number


def main():
    # Читаємо файли
    text1 = read_file("стаття 1.txt")
    text2 = read_file("стаття 2 (1).txt")

    if not text1 or not text2:
        print("Помилка читання файлів!")
        return

    # Підрядки для пошуку
    # Існуючі підрядки (взяті з текстів)
    existing1 = "алгоритм"
    existing2 = "рекомендаційної системи"

    # Вигадані підрядки (не існують у текстах)
    fake1 = "абракадабра_xyz_123"
    fake2 = "неіснуючий_підрядок_тест"

    algorithms = {
        "Боєра-Мура": boyer_moore,
        "КМП": kmp,
        "Рабіна-Карпа": rabin_karp
    }

    print("=" * 70)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ ПОШУКУ ПІДРЯДКА")
    print("=" * 70)

    # Результати для таблиці
    results = {
        "Стаття 1": {"existing": {}, "fake": {}},
        "Стаття 2": {"existing": {}, "fake": {}}
    }

    # Тестування на статті 1
    print(f"\n{'СТАТТЯ 1':^70}")
    print(f"Розмір тексту: {len(text1)} символів")
    print("-" * 70)

    print(f"\nПошук існуючого підрядка: '{existing1}'")
    print(f"{'Алгоритм':<20} | {'Час (сек)':<15} | {'Знайдено':<10}")
    print("-" * 50)
    for name, func in algorithms.items():
        time_taken = measure_time(func, text1, existing1)
        found = func(text1, existing1)
        results["Стаття 1"]["existing"][name] = time_taken
        print(f"{name:<20} | {time_taken:<15.8f} | {found}")

    print(f"\nПошук вигаданого підрядка: '{fake1}'")
    print(f"{'Алгоритм':<20} | {'Час (сек)':<15} | {'Знайдено':<10}")
    print("-" * 50)
    for name, func in algorithms.items():
        time_taken = measure_time(func, text1, fake1)
        found = func(text1, fake1)
        results["Стаття 1"]["fake"][name] = time_taken
        print(f"{name:<20} | {time_taken:<15.8f} | {found}")

    # Тестування на статті 2
    print(f"\n{'СТАТТЯ 2':^70}")
    print(f"Розмір тексту: {len(text2)} символів")
    print("-" * 70)

    print(f"\nПошук існуючого підрядка: '{existing2}'")
    print(f"{'Алгоритм':<20} | {'Час (сек)':<15} | {'Знайдено':<10}")
    print("-" * 50)
    for name, func in algorithms.items():
        time_taken = measure_time(func, text2, existing2)
        found = func(text2, existing2)
        results["Стаття 2"]["existing"][name] = time_taken
        print(f"{name:<20} | {time_taken:<15.8f} | {found}")

    print(f"\nПошук вигаданого підрядка: '{fake2}'")
    print(f"{'Алгоритм':<20} | {'Час (сек)':<15} | {'Знайдено':<10}")
    print("-" * 50)
    for name, func in algorithms.items():
        time_taken = measure_time(func, text2, fake2)
        found = func(text2, fake2)
        results["Стаття 2"]["fake"][name] = time_taken
        print(f"{name:<20} | {time_taken:<15.8f} | {found}")

    # Підсумки
    print("\n" + "=" * 70)
    print("ПІДСУМКИ")
    print("=" * 70)

    # Найшвидший для кожного тексту
    for article in ["Стаття 1", "Стаття 2"]:
        avg_times = {}
        for alg in algorithms.keys():
            avg_times[alg] = (results[article]["existing"][alg] +
                             results[article]["fake"][alg]) / 2
        fastest = min(avg_times, key=avg_times.get)
        print(f"\n{article}:")
        print(f"  Найшвидший алгоритм: {fastest} ({avg_times[fastest]:.8f} сек)")

    # Загальний найшвидший
    total_times = {}
    for alg in algorithms.keys():
        total = 0
        for article in ["Стаття 1", "Стаття 2"]:
            total += results[article]["existing"][alg]
            total += results[article]["fake"][alg]
        total_times[alg] = total / 4

    overall_fastest = min(total_times, key=total_times.get)
    print(f"\nЗагальний найшвидший алгоритм: {overall_fastest}")
    print(f"Середній час: {total_times[overall_fastest]:.8f} сек")

    print("\nРейтинг алгоритмів (від найшвидшого):")
    for i, (alg, time) in enumerate(sorted(total_times.items(), key=lambda x: x[1]), 1):
        print(f"  {i}. {alg}: {time:.8f} сек")


if __name__ == "__main__":
    main()
