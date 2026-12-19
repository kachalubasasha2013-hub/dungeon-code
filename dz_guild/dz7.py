class Artifact:
    def __init__(self, name, item_type, price, attack_bonus, hp_bonus):
        self.name = name
        self.item_type = item_type
        self.price = price
        self.attack_bonus = attack_bonus
        self.hp_bonus = hp_bonus


class Hero:
    def __init__(self, name, hero_class, level, hp, attack, gold):
        self.name = name
        self.hero_class = hero_class
        self.level = level
        self.hp = hp
        self.attack = attack
        self.gold = gold
        self.inventory = []

    def buy_artifact(self, artifact):
        if self.gold >= artifact.price:
            self.gold -= artifact.price
            self.inventory.append(artifact)
            return True
        return False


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

heroes = [
    Hero("Бульба", "Warrior", 9, 70, 45, 150),
    Hero("Мерлін", "Mage", 12, 110, 65, 450),
    Hero("Володя", "Rogue", 8, 90, 55, 90),
    Hero("Мертвий", "Mage", 10, 0, 60, 300),
]

alive_heroes = list(filter(lambda h: h.hp > 0, heroes))

for hero in alive_heroes:
    available = list(filter(lambda a: a.price <= hero.gold, artifacts))
    if not available:
        print(f"{hero.name} нічого не купує (залишок {hero.gold})")
        continue
    best_artifact = sorted(available, key=lambda a: a.attack_bonus, reverse=True)[0]
    hero.buy_artifact(best_artifact)
    print(f"{hero.name} купує {best_artifact.name} за {best_artifact.price} (залишок {hero.gold})")

total_spent = sum(map(lambda h: sum(map(lambda a: a.price, h.inventory)), alive_heroes))
print("Усього витрачено золота:", total_spent)
