#!/usr/bin/env python3
"""Простой калькулятор для выполнения базовых арифметических операций."""


def add(x, y):
    """Сложение двух чисел."""
    return x + y


def subtract(x, y):
    """Вычитание двух чисел."""
    return x - y


def multiply(x, y):
    """Умножение двух чисел."""
    return x * y


def divide(x, y):
    """Деление двух чисел."""
    if y == 0:
        raise ValueError("Деление на ноль невозможно!")
    return x / y


def main():
    """Основная функция калькулятора."""
    print("=== Простой калькулятор ===")
    print("Выберите операцию:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")

    while True:
        choice = input("\nВведите номер операции (1-4) или 'q' для выхода: ")

        if choice.lower() == 'q':
            print("До свидания!")
            break

        if choice not in ('1', '2', '3', '4'):
            print("Неверный выбор. Попробуйте снова.")
            continue

        try:
            num1 = float(input("Введите первое число: "))
            num2 = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: введите корректные числа!")
            continue

        try:
            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"

            print(f"Результат: {num1} {operation} {num2} = {result}")
        except ValueError as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
