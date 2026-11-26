numbers = [int(x) for x in input("Введіть числа через пробіл: ").split()]

even_count = 0  
odd_count = 0   

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Парних чисел: {even_count}")
print(f"Непарних чисел: {odd_count}")