numbers = [int(x) for x in input("Введіть список чисел через пробіл: ").split()]
limit = int(input("Введіть граничне число: "))

# Створюємо новий список, залишаючи лише ті елементи, які >= limit
filtered_numbers = [num for num in numbers if num >= limit]

print(f"Оновлений список: {filtered_numbers}")