"""Главное меню приложения"""

from .algorithms import algorithms_menu
from .sorting import sorting_menu
from .structures import structures_menu
from .input_utils import safe_int_input


def show_welcome():
    """Показать приветствие"""
    print("="*60)
    print("           ЛАБОРАТОРНАЯ РАБОТА №3")
    print("    Алгоритмы, сортировки и структуры данных")
    print("="*60)


def main_menu():
    """Главное меню приложения"""
    show_welcome()
    
    while True:
        print("\n=== ГЛАВНОЕ МЕНЮ ===")
        print("1. Алгоритмы (Фибоначчи, Факториал)")
        print("2. Алгоритмы сортировки")
        print("3. Структуры данных (Стек, Очередь)")
        print("4. Выход")
        
        choice = safe_int_input("Выберите опцию (1-4): ", 1, 4)
        
        if choice == 1:
            algorithms_menu()
        elif choice == 2:
            sorting_menu()
        elif choice == 3:
            structures_menu()
        elif choice == 4:
            print("\nДо свидания!")
            break


def run():
    """Запуск приложения"""
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем. До свидания!")
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")
        print("Программа завершена.")