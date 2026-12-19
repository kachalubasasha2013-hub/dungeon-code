class Artifact:
    def __init__(self, name, item_type, price, attack_bonus, hp_bonus):
        self.name = name
        self.item_type = item_type
        self.price = price
        self.attack_bonus = attack_bonus
        self.hp_bonus = hp_bonus

    def __repr__(self):
        return f"{self.name} ({self.price} зол.)"


artifacts = [
    Artifact("Залізний меч", "Зброя", 100, 15, 0),
    Artifact("Посох вогню", "Зброя", 250, 40, 0),
    Artifact("Драконів щит", "Броня", 300, 0, 80),
    Artifact("Кинджал тіней", "Зброя", 180, 30, 0),
    Artifact("Амулет життя", "Аксесуар", 150, 5, 40),
    Artifact("Легендарний лук", "Зброя", 400, 65, 0),
    Artifact("Шолом паладина", "Броня", 220, 5, 50),
    Artifact("Перстень сили", "Аксесуар", 350, 45, 20),
]

weapons = list(filter(lambda a: a.item_type == "Зброя", artifacts))
affordable_items = list(filter(lambda a: a.price <= 250, artifacts))
hp_items = list(filter(lambda a: a.hp_bonus > 0, artifacts))
sorted_by_price_desc = sorted(artifacts, key=lambda a: a.price, reverse=True)
top_3_attack_items = sorted(artifacts, key=lambda a: a.attack_bonus, reverse=True)[:3]
price_labels = list(map(lambda a: f"{a.name} {a.price} золотих", artifacts))
total_shop_price = sum(map(lambda a: a.price, artifacts))

print("1. Зброя:", weapons)
print("2. До 250 монет:", affordable_items)
print("3. З бонусом HP:", hp_items)
print("4. За ціною (спадання):", sorted_by_price_desc)
print("5. Топ-3 за атакою:", top_3_attack_items)
print("6. Формат цін:", price_labels)
print("Загальна вартість магазину:", total_shop_price)