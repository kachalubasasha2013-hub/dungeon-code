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

    def get_total_attack(self):
        return self.attack + sum(map(lambda a: a.attack_bonus, self.inventory))

    def get_total_hp(self):
        return self.hp + sum(map(lambda a: a.hp_bonus, self.inventory))

    def get_power(self):
        return self.level * 10 + self.get_total_attack() * 3 + self.get_total_hp()


sword = Artifact("Залізний меч", "Зброя", 100, 15, 0)
bow = Artifact("Легендарний лук", "Зброя", 400, 65, 0)

bulba = Hero("Бульба", "Warrior", 9, 70, 45, 50)
bulba.inventory.append(sword)

merlin = Hero("Мерлін", "Mage", 12, 110, 65, 50)
merlin.inventory.append(bow)

volodya = Hero("Володя", "Rogue", 8, 90, 55, 90)
dead = Hero("Мертвий", "Mage", 10, 0, 60, 300)

alive_heroes = list(filter(lambda h: h.hp > 0, [bulba, merlin, volodya, dead]))
stats = list(
    map(
        lambda h: (h.name, h.get_total_attack(), h.get_total_hp(), h.get_power()),
        alive_heroes,
    )
)
top_3 = sorted(stats, key=lambda item: item[3], reverse=True)[:3]

print("Усі живі:", stats)
print("Топ-3 найсильніші:", top_3)