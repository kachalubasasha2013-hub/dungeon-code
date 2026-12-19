import random


class Artifact:
    def __init__(self, name, item_type, price, attack_bonus, hp_bonus):
        self.name = name
        self.item_type = item_type
        self.price = price
        self.attack_bonus = attack_bonus
        self.hp_bonus = hp_bonus

    def __repr__(self):
        return f"{self.name} ({self.price})"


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


def loot_generator(pool, count):
    for _ in range(count):
        yield random.choice(pool)


loot = list(loot_generator(artifacts, 10))
from_200 = list(filter(lambda a: a.price >= 200, loot))
atk_30_plus = list(filter(lambda a: a.attack_bonus >= 30, loot))
sorted_loot = sorted(loot, key=lambda a: a.price)
names = list(map(lambda a: a.name, loot))
total_price = sum(map(lambda a: a.price, loot))
sell_60 = total_price * 0.6

print("Назви:", names)
print("Від 200:", from_200)
print("ATK >= 30:", atk_30_plus)
print("За ціною:", sorted_loot)
print("Загальна вартість:", total_price)
print("Продаж 60%:", sell_60)