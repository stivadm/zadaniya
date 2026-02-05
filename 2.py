import math

def read_positive_int(prompt: str = "Введите положительное целое число: ") -> int:
    """
    Запрашивает у пользователя ввод и возвращает положительное целое число (> 0).
    Обрабатывает ошибки: нечисловой ввод, дробные значения, отрицательные числа, ноль.
    """
    while True:
        raw = input(prompt).strip()

        # Пытаемся распознать целое число в строке
        try:
            n = int(raw)
        except ValueError:
            print("Ошибка: нужно ввести целое число (например 5). Попробуйте ещё раз.")
            continue

        if n <= 0:
            print("Ошибка: число должно быть положительным (больше 0). Попробуйте ещё раз.")
            continue

        return n

def factorial(n: int) -> int:
    """
    Вычисляет факториал числа n.
    Оптимизация для больших чисел: используем math.factorial (быстро и надёжно).
    """
    return math.factorial(n)

def main() -> None:
    n = read_positive_int()
    result = factorial(n)
    print(f"Факториал числа {n} равен {result}")

if __name__ == "__main__":
    main()
