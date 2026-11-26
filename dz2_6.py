print("--- МЕНЮ ---")
print("Закуски: 1. Салат (5$), 2. Суп (7$), 0. Без закуски")
print("Основні страви: 1. Курка (10$), 2. Риба (12$), 0. Без основної")
print("Десерти: 1. Морозиво (3$), 2. Фрукти (4$), 0. Без десерту")

# Вибір користувача
z_choice = int(input("Оберіть закуску (0-2): "))
o_choice = int(input("Оберіть основну страву (0-2): "))
d_choice = int(input("Оберіть десерт (0-2): "))
is_regular = input("Ви постійний клієнт? (так/ні): ").strip().lower()

# Визначення цін
z_price = 5 if z_choice == 1 else (7 if z_choice == 2 else 0)
o_price = 10 if o_choice == 1 else (12 if o_choice == 2 else 0)
d_price = 3 if d_choice == 1 else (4 if d_choice == 2 else 0)

total = z_price + o_price + d_price
has_all_three = (z_price > 0 and o_price > 0 and d_price > 0)

# Спеціальна пропозиція: Суп (2) і Риба (2) -> знижка 2$ на десерт
free_drink = False
if z_choice == 2 and o_choice == 2:
    if d_price > 0:
        total -= 2  # знижка 2$ на десерт

# Спеціальна пропозиція: Курка (1) і Морозиво (1) -> безкоштовний напій (Чай)
if o_choice == 1 and d_choice == 1:
    free_drink = True

# Знижка 10% якщо замовлені всі три позиції
if has_all_three:
    total = total * 0.90

# Знижка 15% якщо сума перевищує 20$
if total > 20:
    total = total * 0.85

# Додаткова знижка 5% для постійних клієнтів (підсумовується з іншими)
if is_regular == "так":
    total = total * 0.95

print(f"\nПідсумкова сума до сплати: {total:.2f}$")
if free_drink:
    print("Бонус: Вам додано безкоштовний напій (Чай)!")