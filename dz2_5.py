amount = float(input("Введіть суму кредиту ($): "))
years = int(input("Введіть термін (у роках): "))

# Визначаємо ставку згідно з умовами
if amount <= 10000:
    if years <= 3:
        rate = 0.08
    else:
        rate = 0.10
elif amount <= 50000:
    if years <= 3:
        rate = 0.12
    else:
        rate = 0.15
else:
  # Понад 50 000$ на будь-який термін
    rate = 0.20

# Розрахунок загальної суми до виплати (з урахуванням відсотків за весь період)
total_pay = amount + (amount * rate * years)
monthly_pay = total_pay / (years * 12)

print(f"Процентна ставка: {int(rate * 100)}%")
print(f"Загальна сума до виплати: {total_pay:.2f}$")
print(f"Щомісячний платіж: {monthly_pay:.2f}$")