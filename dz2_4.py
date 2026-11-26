def calculate_salary(sales):
    base = 200
    if sales <= 500:
        bonus = sales * 0.03
    elif sales <= 1000:
        bonus = sales * 0.05
    else:
        bonus = sales * 0.08
    return base + bonus

# Вводимо продаж для трьох менеджерів
s1 = float(input("Введіть рівень продажів 1-го менеджера: "))
s2 = float(input("Введіть рівень продажів 2-го менеджера: "))
s3 = float(input("Введіть рівень продажів 3-го менеджера: "))

sal1 = calculate_salary(s1)
sal2 = calculate_salary(s2)
sal3 = calculate_salary(s3)

# Визначаємо найкращого (хто продав на найбільшу суму)
best_manager = 1
max_sales = s1

if s2 > max_sales:
    max_sales = s2
    best_manager = 2
if s3 > max_sales:
    max_sales = s3
    best_manager = 3

# Нараховуємо премію 200$ найкращому
if best_manager == 1:
    sal1 += 200
elif best_manager == 2:
    sal2 += 200
else:
    sal3 += 200

print(f"\nЗарплата 1-го менеджера: {sal1}$")
print(f"Зарплата 2-го менеджера: {sal2}$")
print(f"Зарплата 3-го менеджера: {sal3}$")
print(f"Найкращий менеджер — №{best_manager} (отримав премію 200$)!")