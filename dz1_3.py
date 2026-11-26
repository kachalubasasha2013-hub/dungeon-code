sume = float(input("Введіть суму покупки: "))
age = int(input("Введіть вік покупця: "))

if age < 18:
    discount = 0.10
elif age <= 60:
    discount = 0.05
else:
    discount = 0.15

final_sume = sume * (1 - discount)
print(f"Фінальна сума покупки: {final_sume}")