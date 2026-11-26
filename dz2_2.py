print("Оберіть напрямок дзвінка:")
print("1. Київстар -> Київстар (без націнки)")
print("2. Київстар -> Vodafone (націнка 20%)")
print("3. Vodafone -> Інший оператор (націнка 30%)")

choice = int(input("Ваш вибір (1-3): "))
cost = float(input("Введіть базову вартість розмови: "))

if choice == 1:
    final_cost = cost
elif choice == 2:
    final_cost = cost * 1.20
elif choice == 3:
    final_cost = cost * 1.30
else:
    final_cost = 0
    print("Невірний вибір оператора!")

if choice in [1, 2, 3]:
    print(f"Підсумкова вартість розмови: {final_cost:.2f}")