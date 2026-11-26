expression = input("Введіть арифметичний вираз (наприклад, 23+12): ").strip()

# Шукаємо знак операції та розділяємо рядок
operator = None
for op in ['+', '-', '*', '/']:
    if op in expression:
        operator = op
        break

if operator:
    parts = expression.split(operator)
    if len(parts) == 2:
        try:
            num1 = float(parts[0])
            num2 = float(parts[1])
            
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    result = "Помилка: ділення на нуль!"
                else:
                    result = num1 / num2
                    
            print(f"Результат: {result}")
        except ValueError:
            print("Помилка: введіть коректні числа.")
    else:
        print("Помилка: некоректний формат виразу.")
else:
    print("Помилка: не знайдено підтримуваної операції (+, -, *, /).")