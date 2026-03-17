"""Меню алгоритмов сортировки"""

from domain.sort import (
    bubble_sort,
    bucket_sort,
    counting_sort,
    heap_sort,
    quick_sort,
    radix_sort,
)
from .input_utils import safe_int_input, safe_float_input, safe_list_input, print_result, pause, confirm_default


def get_int_array():
    """Получить массив целых чисел от пользователя"""
    default_array = [1, 3, -1, 2, -8, 7, -3, 5]
    
    if confirm_default(default_array, f"Использовать массив по умолчанию {default_array}?"):
        return default_array
    
    return safe_list_input("Введите числа через пробел: ", int)


def get_float_array():
    """Получить массив чисел с плавающей точкой от пользователя"""
    default_array = [0.1, 0.3, 0.1, 0.321432, 0.231, 0.7, 0.12313, 0.2342]
    
    if confirm_default(default_array, f"Использовать массив по умолчанию {default_array}?"):
        return default_array
    
    print("Введите числа от 0.0 до 1.0 через пробел:")
    while True:
        arr = safe_list_input("Числа: ", float)
        if all(0.0 <= x < 1.0 for x in arr):
            return arr
        print("Ошибка: все числа должны быть в диапазоне [0.0, 1.0)")


def get_positive_int_array():
    """Получить массив положительных целых чисел"""
    default_array = [1, 3, 1, 2, 8, 7, 3, 5]
    
    if confirm_default(default_array, f"Использовать массив по умолчанию {default_array}?"):
        return default_array
    
    print("Введите положительные числа через пробел:")
    while True:
        arr = safe_list_input("Числа: ", int)
        if all(x >= 0 for x in arr):
            return arr
        print("Ошибка: все числа должны быть >= 0")


def sorting_menu():
    """Главное меню сортировок"""
    while True:
        print("\n=== Алгоритмы сортировки ===")
        print("1. Быстрая сортировка")
        print("2. Сортировка пузырьком")
        print("3. Сортировка кучей")
        print("4. Сортировка подсчётом")
        print("5. Поразрядная сортировка")
        print("6. Карманная сортировка")
        print("7. Назад")
        
        choice = safe_int_input("Выберите опцию (1-7): ", 1, 7)
        
        if choice == 1:
            arr = get_int_array()
            result = quick_sort(arr)
            print_result("Быстрая сортировка", result)
            pause()
            
        elif choice == 2:
            arr = get_int_array()
            result = bubble_sort(arr)
            print_result("Сортировка пузырьком", result)
            pause()
            
        elif choice == 3:
            arr = get_int_array()
            result = heap_sort(arr)
            print_result("Сортировка кучей", result)
            pause()
            
        elif choice == 4:
            arr = get_int_array()
            result = counting_sort(arr)
            print_result("Сортировка подсчётом", result)
            pause()
            
        elif choice == 5:
            arr = get_positive_int_array()
            base = 10
            if not confirm_default(base, f"Использовать основание системы счисления {base}?"):
                base = safe_int_input("Введите основание (>= 2): ", 2)
            result = radix_sort(arr, base=base)
            print_result(f"Поразрядная сортировка (основание {base})", result)
            pause()
            
        elif choice == 6:
            arr = get_float_array()
            buckets = len(arr)
            if not confirm_default(buckets, f"Использовать {buckets} бакетов?"):
                buckets = safe_int_input("Введите количество бакетов (>= 1): ", 1)
            result = bucket_sort(arr, buckets=buckets)
            print_result(f"Карманная сортировка ({buckets} бакетов)", result)
            pause()
            
        elif choice == 7:
            break