numbers = [int(x) for x in input("Введіть числа через пробіл: ").split()]

non_negatives = sorted([num for num in numbers if num >= 0])

result = []
non_neg_index = 0

for num in numbers:
    if num < 0:
        result.append(num)  
    else:
        result.append(non_negatives[non_neg_index]) 
        non_neg_index += 1

print(f"Результат сортування: {result}")