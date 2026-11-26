numbers = [int(x) for x in input("Введіть числа через пробіл: ").split()]

if numbers:
    max_num = max(numbers)
    min_num = min(numbers)
    print(f"Максимальне значення: {max_num}")
    print(f"Мінімальне значення: {min_num}")
else:
    print("Список порожній.")