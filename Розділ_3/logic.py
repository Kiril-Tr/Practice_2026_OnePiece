def calculate_square(value):
    try:
        num = float(value)
        return f"Результат: {num ** 2}"
    except ValueError:
        return "Помилка: введіть число"