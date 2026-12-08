import random


class Item:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


class Weapon(Item):
    def __init__(self, name, damage_bonus):
        super().__init__(name)
        self.damage_bonus = damage_bonus

    def __str__(self):
        return f"Зброя: {self.name} (+{self.damage_bonus} до атаки)"


class Potion(Item):
    def __init__(self, name, heal_amount):
        super().__init__(name)
        self.heal_amount = heal_amount

    def __str__(self):
        return f"Зілля: {self.name} (+{self.heal_amount} HP)"


class Hero:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.inventory = []

    def is_alive(self):
        return self.hp > 0

    def hit(self, enemy):
        print(f"{self.name} атакує {enemy.name} на {self.attack} шкоди!")
        enemy.hp = max(0, enemy.hp - self.attack)

    def add_to_inventory(self, item):
        self.inventory.append(item)
        print(f"🎒 {self.name} отримав трофей: {item}")

    def show_inventory(self):
        print(f"\n--- Інвентар героя {self.name} ---")
        if not self.inventory:
            print("Порожньо")
        else:
            for i, item in enumerate(self.inventory, 1):
                print(f"{i}. {item}")


class Boss:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack

    def is_alive(self):
        return self.hp > 0

    def hit(self, hero):
        print(f"{self.name} завдає удару {hero.name} на {self.attack} шкоди!")
        hero.hp = max(0, hero.hp - self.attack)


class FinalBoss(Boss):
    def __init__(self, name, hp, attack):
        super().__init__(name, hp, attack)
        self.healed = False

    def hit(self, hero):
        if self.hp < self.max_hp * 0.5 and not self.healed:
            heal_points = int(self.max_hp * 0.3)
            self.hp += heal_points
            self.healed = True
            print(f"🔥 {self.name} використовує темну регенерацію і відновлює {heal_points} HP! (Поточне HP: {self.hp})")
        else:
            super().hit(hero)

    def drop(self):
        loot_pool = [
            Weapon("Меч Дракона", 25),
            Weapon("Крижаний Клинок", 18),
            Potion("Еліксир Безсмертя", 50),
            Potion("Велике зілля здоров'я", 30)
        ]
        return random.choice(loot_pool)


def battle(hero, boss):
    print(f"⚔️ Бій починається: {hero.name} (HP: {hero.hp}) проти {boss.name} (HP: {boss.hp})!\n")
    round_num = 1
    while hero.is_alive() and boss.is_alive():
        print(f"--- Раунд {round_num} ---")
        hero.hit(boss)
        if boss.is_alive():
            boss.hit(hero)
        print(f"Стан: {hero.name} [{hero.hp} HP] | {boss.name} [{boss.hp} HP]\n")
        round_num += 1

    if hero.is_alive():
        print(f"🏆 Перемога! {boss.name} переможений!")
        loot = boss.drop()
        hero.add_to_inventory(loot)
        hero.show_inventory()
    else:
        print(f"💀 {hero.name} зазнав поразки...")


if __name__ == "__main__":
    player = Hero("Артур", hp=150, attack=30)
    final_boss = FinalBoss("Володар Тіней", hp=160, attack=22)
    battle(player, final_boss)