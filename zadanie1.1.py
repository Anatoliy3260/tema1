import random
import time
import matplotlib.pyplot as plt


# 1 Реализация алгоритма линейного поиска
def linear_search(arr, target):
    """
    Линейный поиск элемента в списке.

    Args:
        arr: список для поиска
        target: элемент для поиска

    Returns:
        int: индекс элемента или -1 если не найден
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# 2 Анализ сложности алгоритма
"""
Временная сложность (Time Complexity):
- Худший случай: O(n) - элемент в конце списка или отсутствует
- Средний случай: O(n) - элемент в середине списка
- Лучший случай: O(1) - элемент в начале списка
Пространственная сложность (Space Complexity): 
- O(1) - используется постоянное количество дополнительной памяти
  (только переменные i и target)
Обоснование:
Алгоритм последовательно проверяет каждый элемент списка.
В худшем случае требуется n сравнений, где n - размер списка.
Дополнительная память не зависит от размера входных данных.
"""


# 3 Создание списка и тестирование поиска
def test_linear_search():
    """Тестирование линейного поиска  случайных данных"""


    random.seed(42)
    test_list = [random.randint(0, 1000) for _ in range(100)]

    print("Список для тестирования (первые 10 элементов):")
    print(test_list[:10])
    print(f"Размер списка: {len(test_list)} элементов")
    print()


    test_values = [
        test_list[0],
        test_list[49],
        test_list[99],
        9999,
        test_list[25]
    ]

    results = []
    for value in test_values:
        start_time = time.time()
        result = linear_search(test_list, value)
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000

        results.append({
            'value': value,
            'index': result,
            'time_ms': execution_time
        })

        if result != -1:
            print(f"Элемент {value} найден по индексу {result}. Время: {execution_time:.6f} мс")
        else:
            print(f"Элемент {value} не найден. Время: {execution_time:.6f} мс")

    return results


# 4 Сравнение времени выполнения для разных размеров списков
def performance_comparison():
    """Сравнение производительности для разных размеров списков"""

    sizes = [10, 100, 500, 1000, 2000, 5000]
    execution_times = []

    for size in sizes:

        test_list = [random.randint(0, 10000) for _ in range(size)]
        target = test_list[-1]


        start_time = time.time()
        linear_search(test_list, target)
        end_time = time.time()

        execution_time = (end_time - start_time) * 1000  
        execution_times.append(execution_time)

        print(f"Размер списка: {size:4d} | Время выполнения: {execution_time:.6f} мс")


    plt.figure(figsize=(10, 6))
    plt.plot(sizes, execution_times, 'bo-', linewidth=2, markersize=8)
    plt.title('Зависимость времени выполнения линейного поиска от размера списка')
    plt.xlabel('Размер списка (элементов)')
    plt.ylabel('Время выполнения (миллисекунды)')
    plt.grid(True, alpha=0.3)
    plt.xticks(sizes)


    for i, (size, time_val) in enumerate(zip(sizes, execution_times)):
        plt.annotate(f'{time_val:.4f} мс', (size, time_val),
                     xytext=(5, 5), textcoords='offset points')

    plt.tight_layout()
    plt.savefig('linear_search_performance.png', dpi=300, bbox_inches='tight')
    plt.show()

    return sizes, execution_times



if __name__ == "__main__":
    print("=" * 60)
    print("ЛИНЕЙНЫЙ ПОИСК - РЕАЛИЗАЦИЯ И АНАЛИЗ")
    print("=" * 60)

    print("\n1. РЕАЛИЗАЦИЯ АЛГОРИТМА")
    print("Функция linear_search(arr, target) реализована")

    print("\n2. АНАЛИЗ СЛОЖНОСТИ")
    print("Временная сложность: O(n)")
    print("Пространст венная сложность: O(1)")

    print("\n3. ТЕСТИРОВАНИЕ НА 100 СЛУЧАЙНЫХ ЧИСЛАХ")
    test_results = test_linear_search()

    print("\n4. СРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ")
    sizes, times = performance_comparison()

    print("\nВЫВОДЫ:")
    print("- Лине йный поиск прост в реализации")
    print("- Время выполнения растет линейно с увеличением размера списка")
    print("- Эффе ктивен для небольших списков или когда элемент в начале")
    print("- Для больших списков лучше использовать бинарный поиск")