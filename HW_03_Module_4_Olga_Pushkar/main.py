import random
import timeit
from typing import List


# ======================
# Алгоритми сортування 
# =====================

def insertion_sort(lst: List[int]) -> List[int]:
    """Сортування вставками (Insertion Sort).
    
    Складність: O(N^2) у найгіршому/середньому випадку, O(N) у найкращому.
    """
    arr = lst.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def selection_sort(lst: List[int]) -> List[int]:
    """Сортування вибором (Selection Sort).
    
    Складність: O(N^2) у всіх випадках.
    """
    arr = lst.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def merge(left: List[int], right: List[int]) -> List[int]:
    """Допоміжна функція для об'єднання двох відсортованих списків."""
    merged: List[int] = []
    left_index, right_index = 0, 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def merge_sort(arr: List[int]) -> List[int]:
    """Сортування злиттям (Merge Sort).
    
    Складність: O(N log N) у всіх випадках.
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


def quicksort(arr: List[int]) -> List[int]:
    """Швидке сортування (Quick Sort).
    
    Складність: O(N log N) у середньому, O(N^2) у найгіршому випадку.
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)


def shell_sort(lst: List[int]) -> List[int]:
    """Сортування Шелла (Shell Sort).
    
    Складність: O(N log^2 N) або залежно від послідовності кроків.
    """
    arr = lst.copy()
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2

    return arr


def counting_sort_for_radix(arr: List[int], position: int) -> None:
    """Допоміжна функція розрядного сортування за вказаним розрядом."""
    size = len(arr)
    output = [0] * size
    count = [0] * 10

    for i in range(size):
        index = (arr[i] // position) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    i = size - 1
    while i >= 0:
        index = (arr[i] // position) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    for i in range(size):
        arr[i] = output[i]


def radix_sort(lst: List[int]) -> List[int]:
    """Розрядне сортування (Radix Sort).
    
    Складність: O(d * (N + k)), де d - кількість розрядів.
    """
    if not lst:
        return lst
    arr = lst.copy()
    max_num = max(arr)
    position = 1
    while max_num // position > 0:
        counting_sort_for_radix(arr, position)
        position *= 10
    return arr


# ==============================================================================
# Точка входу для тестування та заміру часу
# ==============================================================================

def main() -> None:
    """Функція для заміру часу виконання алгоритмів та виводу порівняльної таблиці."""
    random.seed(42)
    data_small: List[int] = [random.randint(0, 1_000) for _ in range(1_000)]
    data_medium: List[int] = [random.randint(0, 10_000) for _ in range(10_000)]

    number_of_runs: int = 10

    # Заміри для малого набору даних (1 000 елементів)
    time_small_insertion = timeit.timeit(lambda: insertion_sort(data_small), number=number_of_runs)
    time_small_selection = timeit.timeit(lambda: selection_sort(data_small), number=number_of_runs)
    time_small_merge = timeit.timeit(lambda: merge_sort(data_small), number=number_of_runs)
    time_small_quicksort = timeit.timeit(lambda: quicksort(data_small), number=number_of_runs)
    time_small_shell = timeit.timeit(lambda: shell_sort(data_small), number=number_of_runs)
    time_small_radix = timeit.timeit(lambda: radix_sort(data_small), number=number_of_runs)
    time_small_timsort = timeit.timeit(lambda: sorted(data_small), number=number_of_runs)
    time_small_timsort_s = timeit.timeit(lambda: data_small.copy().sort(), number=number_of_runs)

    # Заміри для середнього набору даних (10 000 елементів)
    time_medium_insertion = timeit.timeit(lambda: insertion_sort(data_medium), number=number_of_runs)
    time_medium_selection = timeit.timeit(lambda: selection_sort(data_medium), number=number_of_runs)
    time_medium_merge = timeit.timeit(lambda: merge_sort(data_medium), number=number_of_runs)
    time_medium_quicksort = timeit.timeit(lambda: quicksort(data_medium), number=number_of_runs)
    time_medium_shell = timeit.timeit(lambda: shell_sort(data_medium), number=number_of_runs)
    time_medium_radix = timeit.timeit(lambda: radix_sort(data_medium), number=number_of_runs)
    time_medium_timsort = timeit.timeit(lambda: sorted(data_medium), number=number_of_runs)
    time_medium_timsort_s = timeit.timeit(lambda: data_medium.copy().sort(), number=number_of_runs)

    # Друк таблиці результатів
    print(f"{'| Algorithm': <20} | {'Time small data (s)': <20} | {'Time medium data (s)': <20}")
    print(f":{'-'*19} | :{'-'*19} | :{'-'*19}")
    print(f"{'| Insertion sort': <20} | {time_small_insertion:<20.5f} | {time_medium_insertion:<20.5f}")
    print(f"{'| Selection sort': <20} | {time_small_selection:<20.5f} | {time_medium_selection:<20.5f}")
    print(f"{'| Merge sort': <20} | {time_small_merge:<20.5f} | {time_medium_merge:<20.5f}")
    print(f"{'| Quicksort': <20} | {time_small_quicksort:<20.5f} | {time_medium_quicksort:<20.5f}")
    print(f"{'| Shell sort': <20} | {time_small_shell:<20.5f} | {time_medium_shell:<20.5f}")
    print(f"{'| Radix sort': <20} | {time_small_radix:<20.5f} | {time_medium_radix:<20.5f}")
    print(f"{'| Tim sort (sorted)': <20} | {time_small_timsort:<20.5f} | {time_medium_timsort:<20.5f}")
    print(f"{'| Tim sort (.sort)': <20} | {time_small_timsort_s:<20.5f} | {time_medium_timsort_s:<20.5f}")


if __name__ == '__main__':
    main()
