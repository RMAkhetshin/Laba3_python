"""Меню алгоритмов"""

from domain.algo.fib import fibonacci, fibonacci_recursive
from domain.algo.factorial import factor, factor_recursive
from .input_utils import safe_int_input, print_result, pause


def fibonacci_menu():
    """Меню для алгоритмов Фибоначчи"""
    while True:
        print("\n=== Алгоритмы Фибоначчи ===")
        print("1. Итеративный алгоритм")
        print("2. Рекурсивный алгоритм")
        print("3. Назад")
        
        choice = safe_int_input("Выберите опцию (1-3): ", 1, 3)
        
        if choice == 1:
            n = safe_int_input("Введите n (0-20577): ", 0, 20577)
            result = fibonacci(n)
            print_result(f"fibonacci({n})", result)
            pause()
            
        elif choice == 2:
            n = safe_int_input("Введите n (0-30, рекурсия медленная): ", 0, 30)
            result = fibonacci_recursive(n)
            print_result(f"fibonacci_recursive({n})", result)
            pause()
            
        elif choice == 3:
            break


def factorial_menu():
    """Меню для алгоритмов факториала"""
    while True:
        print("\n=== Алгоритмы факториала ===")
        print("1. Итеративный алгоритм")
        print("2. Рекурсивный алгоритм")
        print("3. Назад")
        
        choice = safe_int_input("Выберите опцию (1-3): ", 1, 3)
        
        if choice == 1:
            n = safe_int_input("Введите n (0-1558): ", 0, 1558)
            result = factor(n)
            print_result(f"factor({n})", result)
            pause()
            
        elif choice == 2:
            n = safe_int_input("Введите n (0-996, рекурсия ограничена): ", 0, 996)
            result = factor_recursive(n)
            print_result(f"factor_recursive({n})", result)
            pause()
            
        elif choice == 3:
            break


def algorithms_menu():
    """Главное меню алгоритмов"""
    while True:
        print("\n=== Алгоритмы ===")
        print("1. Фибоначчи")
        print("2. Факториал")
        print("3. Назад")
        
        choice = safe_int_input("Выберите опцию (1-3): ", 1, 3)
        
        if choice == 1:
            fibonacci_menu()
        elif choice == 2:
            factorial_menu()
        elif choice == 3:
            break