import random

def read_int_in_range(prompt: str, low: int, high: int) -> int:
    """Читает целое число в диапазоне [low, high], обрабатывая ошибки ввода."""
    while True:
        raw = input(prompt).strip()

        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue

        if value < low or value > high:
            print(f"Ошибка: число должно быть в диапазоне от {low} до {high}.")
            continue

        return value

def guess_number_game(low: int = 1, high: int = 100, max_attempts: int = 7) -> None:
    """
    Игра 'Угадай число':
    - загадывает число в диапазоне [low, high]
    - дает ограниченное число попыток
    - подсказывает: слишком маленькое/большое
    """
    if low >= high:
        raise ValueError("Неверный диапазон: low должен быть меньше high.")
    if max_attempts <= 0:
        raise ValueError("max_attempts должен быть положительным числом.")

    secret = random.randint(low, high)

    print("Игра: 'Угадай число'")
    print(f"Я загадал число от {low} до {high}.")
    print(f"У вас {max_attempts} попыток.\n")

    for attempt in range(1, max_attempts + 1):
        remaining = max_attempts - attempt
        guess = read_int_in_range(
            prompt=f"Попытка {attempt}/{max_attempts}. Ваше число: ",
            low=low,
            high=high
        )

        if guess == secret:
            print(f"Поздравляю! Вы угадали число {secret} за {attempt} попыток.")
            return
        elif guess < secret:
            hint = "Слишком маленькое число."
        else:
            hint = "Слишком большое число."

        if remaining > 0:
            print(f"{hint} Осталось попыток: {remaining}.\n")
        else:
            print(f"{hint}\n")

    print(f"Попытки закончились. Загаданное число было: {secret}.")

def main() -> None:
    # Можно менять параметры игры при необходимости:
    # guess_number_game(low=1, high=1000, max_attempts=10)
    guess_number_game()

if __name__ == "__main__":
    main()
