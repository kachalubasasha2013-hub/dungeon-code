numbers = [int(x) for x in input("Введіть числа через пробіл: ").split()]

# 1. Збираємо всі невід'ємні числа ( >= 0 ) та сортуємо їх за зростанням
non_negatives = sorted([num for num in numbers if num >= 0])

# 2. Вставляємо відсортовані невід'ємні назад на місця невід'ємних, 
# залишаючи від'ємні недоторканими на їхніх індексах
result = []
non_neg_index = 0

for num in numbers:
    if num < 0:
        result.append(num)  # Від'ємне залишається на своєму місці
    else:
        result.append(non_negatives[non_neg_index])  # Беремо наступне відсортоване невід'ємне
        non_neg_index += 1

print(f"Результат сортування: {result}")