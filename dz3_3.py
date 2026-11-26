import random

# Генеруємо список з 15 випадкових чисел в діапазоні від -10 до 10 для прикладу
numbers = [random.randint(-10, 10) for _ in range(15)]
print(f"Згенерований список: {numbers}")

neg_count = 0
pos_count = 0
zero_count = 0

min_positive = None  # Початково значення не визначене
max_negative = None  # Початково значення не визначене

for num in numbers:
    if num > 0:
        pos_count += 1
        if min_positive is None or num < min_positive:
            min_positive = num
    elif num < 0:
        neg_count += 1
        if max_negative is None or num > max_negative:
            max_negative = num
    else:
        zero_count += 1

print(f"Кількість додатних: {pos_count}")
print(f"Кількість від'ємних: {neg_count}")
print(f"Кількість нулів: {zero_count}")
print(f"Мінімальний додатний елемент: {min_positive}")
print(f"Максимальний від'ємний елемент: {max_negative}")