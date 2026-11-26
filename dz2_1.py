number = float(input("Введіть число: "))
power = int(input("Введіть степінь (від 0 до 7): "))

if 0 <= power <= 7:
    result = number ** power
    print(f"Результат: {result}")
else:
    print("Помилка: степінь має бути в діапазоні від 0 до 7.")