import random


class Character:
    def __init__(self, name: str, hp: int, max_hp: int, attack: int):
        self.name = name
        self._max_hp = max_hp
        self._hp = max(0, min(hp, max_hp))
        self.attack = attack

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        if value < 0:
            self._hp = 0
        elif value > self._max_hp:
            self._hp = self._max_hp
        else:
            self._hp = value

    @property
    def is_alive(self) -> bool:
        return self._hp > 0

    def hit(self, target: "Character") -> tuple[int, bool]:
        """Завдає удару цілі з 20% шансом критичного удару (подвійна шкода)."""
        is_crit = random.random() < 0.20
        damage = self.attack * 2 if is_crit else self.attack
        target.hp = target.hp - damage
        return damage, is_crit


class Hero(Character):
    total_hits: int = 0

    def hit(self, target: "Character") -> tuple[int, bool]:
        Hero.total_hits += 1
        return super().hit(target)


class Enemy(Character):
    def __repr__(self) -> str:
        return f"Enemy(name={self.name!r}, hp={self.hp}/{self._max_hp}, attack={self.attack})"


def run_battle(hero: Hero, enemy: Enemy, battle_num: int) -> None:
    battle_log: list[str] = []
    rounds = 0
    crits = 0

    while hero.is_alive and enemy.is_alive:
        rounds += 1
        battle_log.append(f"--- Раунд {rounds} ---")

        dmg, is_crit = hero.hit(enemy)
        if is_crit:
            crits += 1
        crit_text = " [КРИТИЧНИЙ УДАР]" if is_crit else ""
        battle_log.append(
            f"{hero.name} б'є {enemy.name} на {dmg} шкоди{crit_text} (HP ворога: {enemy.hp})"
        )

        if not enemy.is_alive:
            break

        e_dmg, e_crit = enemy.hit(hero)
        if e_crit:
            crits += 1
        e_crit_text = " [КРИТИЧНИЙ УДАР]" if e_crit else ""
        battle_log.append(
            f"{enemy.name} б'є {hero.name} на {e_dmg} шкоди{e_crit_text} (HP героя: {hero.hp})"
        )

    print(f"\n=== БІЙ #{battle_num} ===")
    for line in battle_log:
        print(line)

    print("\n--- Статистика ---")
    print(f"Кількість раундів: {rounds}")
    print(f"Кількість критичних ударів: {crits}")
    print(f"Усього ударів усіх героїв (Hero.total_hits): {Hero.total_hits}")


if __name__ == "__main__":
    sample_enemy = Enemy("Гоблін", hp=40, max_hp=40, attack=8)
    print("Перевірка __repr__:", repr(sample_enemy))

    for i in range(1, 4):
        hero = Hero("Воїн", hp=100, max_hp=100, attack=16)
        enemy = Enemy("Огр", hp=90, max_hp=90, attack=12)
        run_battle(hero, enemy, i)


# Чому HP захищений через @property і що б сталося без цього:
# Властивість @property разом із @hp.setter контролює зміну HP і не дозволяє
# здоров'ю опуститися нижче 0 або перевищити максимум. Без цього будь-який код
# міг би задати hero.hp = -999 чи hero.hp = 999999 напряму, що зламало б
# перевірку смерті, розрахунок шкоди та логіку бою.10000
1000
100
10
1
0

# ������ ��������� ���� 20% �� total_hits

# ������ ������ ��� �� ����������

# ������ __repr__ ��� Enemy �� �������� ��� property
