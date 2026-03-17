"""Меню структур данных"""

from domain.structures.queue import TwoStackQueue
from domain.structures.stack import MinStack
from .input_utils import safe_int_input, pause


def stack_menu():
    """Интерактивное меню для работы со стеком"""
    print("\n=== Стек с поддержкой минимума ===")
    s = MinStack()
    
    while True:
        print(f"\nТекущий стек: {s.list() if not s.is_empty() else 'пустой'}")
        if not s.is_empty():
            try:
                print(f"Минимальный элемент: {s.min()}")
            except ValueError:
                pass
        
        print("\n1. Push (добавить элемент)")
        print("2. Pop (удалить элемент)")
        print("3. Peek (посмотреть верхний элемент)")
        print("4. Min (минимальный элемент)")
        print("5. Назад")
        
        choice = safe_int_input("Выберите опцию (1-5): ", 1, 5)
        
        if choice == 1:
            value = safe_int_input("Введите элемент: ")
            s.push(value)
            print(f"Элемент {value} добавлен")
            
        elif choice == 2:
            try:
                value = s.pop()
                print(f"Удален элемент: {value}")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == 3:
            try:
                value = s.peek()
                print(f"Верхний элемент: {value}")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == 4:
            try:
                value = s.min()
                print(f"Минимальный элемент: {value}")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == 5:
            break
            
        if choice != 5:
            pause()


def queue_menu():
    """Интерактивное меню для работы с очередью"""
    print("\n=== Очередь на двух стеках ===")
    q = TwoStackQueue()
    
    while True:
        print(f"\nДлина очереди: {len(q)}")
        print(f"Пустая: {'Да' if q.is_empty() else 'Нет'}")
        if not q.is_empty():
            try:
                print(f"Первый элемент: {q.front()}")
            except ValueError:
                pass
        
        print("\n1. Enqueue (добавить элемент)")
        print("2. Dequeue (удалить элемент)")
        print("3. Front (посмотреть первый элемент)")
        print("4. Назад")
        
        choice = safe_int_input("Выберите опцию (1-4): ", 1, 4)
        
        if choice == 1:
            value = safe_int_input("Введите элемент: ")
            q.enqueue(value)
            print(f"Элемент {value} добавлен в очередь")
            
        elif choice == 2:
            try:
                value = q.dequeue()
                print(f"Удален элемент: {value}")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == 3:
            try:
                value = q.front()
                print(f"Первый элемент: {value}")
            except ValueError as e:
                print(f"Ошибка: {e}")
                
        elif choice == 4:
            break
            
        if choice != 4:
            pause()


def structures_menu():
    """Главное меню структур данных"""
    while True:
        print("\n=== Структуры данных ===")
        print("1. Стек с поддержкой минимума")
        print("2. Очередь на двух стеках")
        print("3. Назад")
        
        choice = safe_int_input("Выберите опцию (1-3): ", 1, 3)
        
        if choice == 1:
            stack_menu()
        elif choice == 2:
            queue_menu()
        elif choice == 3:
            break