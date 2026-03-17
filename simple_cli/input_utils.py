"""Утилиты для безопасного ввода данных"""


def safe_int_input(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int:
    """Безопасный ввод целого числа с валидацией диапазона"""
    while True:
        try:
            value = int(input(prompt))
            
            if min_val is not None and value < min_val:
                print(f"Ошибка: значение должно быть >= {min_val}")
                continue
                
            if max_val is not None and value > max_val:
                print(f"Ошибка: значение должно быть <= {max_val}")
                continue
                
            return value
        except ValueError:
            print("Ошибка: введите корректное целое число")


def safe_float_input(prompt: str, min_val: float | None = None, max_val: float | None = None) -> float:
    """Безопасный ввод числа с плавающей точкой с валидацией диапазона"""
    while True:
        try:
            value = float(input(prompt))
            
            if min_val is not None and value < min_val:
                print(f"Ошибка: значение должно быть >= {min_val}")
                continue
                
            if max_val is not None and value > max_val:
                print(f"Ошибка: значение должно быть <= {max_val}")
                continue
                
            return value
        except ValueError:
            print("Ошибка: введите корректное число")


def safe_list_input(prompt: str, element_type=int, separator: str = " ") -> list:
    """Безопасный ввод списка элементов"""
    while True:
        try:
            user_input = input(prompt)
            if not user_input.strip():
                return []
                
            elements = user_input.strip().split(separator)
            return [element_type(elem.strip()) for elem in elements if elem.strip()]
        except ValueError:
            print(f"Ошибка: все элементы должны быть типа {element_type.__name__}")


def confirm_default(default_value, prompt: str) -> bool:
    """Подтверждение использования значения по умолчанию"""
    response = input(f"{prompt} (y/n): ").strip().lower()
    return response in ['y', 'yes', 'да', 'д', '']


def print_result(title: str, result) -> None:
    """Красивый вывод результата"""
    print(f"\n{'='*50}")
    print(f"Результат: {title}")
    print(f"{'='*50}")
    print(f"{result}")
    print(f"{'='*50}\n")


def pause() -> None:
    """Пауза для просмотра результата"""
    input("Нажмите Enter для продолжения...")