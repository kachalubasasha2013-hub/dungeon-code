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


def run_battle(hero: Hero, enemy: Enemy, battle_number: int) -> None:
    battle_log: list[str] = []
    round_num = 0
    crit_count = 0

    while hero.is_alive and enemy.is_alive:
        round_num += 1
        battle_log.append(f"--- Раунд {round_num} ---")

        dmg, is_crit = hero.hit(enemy)
        if is_crit:
            crit_count += 1
        crit_mark = " [КРИТИЧНИЙ УДАР]" if is_crit else ""
        battle_log.append(
            f"{hero.name} б'є {enemy.name} на {dmg} шкоди{crit_mark} (HP ворога: {enemy.hp})"
        )

        if not enemy.is_alive:
            break

        e_dmg, e_crit = enemy.hit(hero)
        if e_crit:
            crit_count += 1
        e_crit_mark = " [КРИТИЧНИЙ УДАР]" if e_crit else ""
        battle_log.append(
            f"{enemy.name} б'є {hero.name} на {e_dmg} шкоди{e_crit_mark} (HP героя: {hero.hp})"
        )

    print(f"\n================ БІЙ #{battle_number} ================")
    for entry in battle_log:
        print(entry)

    print("\n--- Статистика бою ---")
    print(f"Кількість раундів: {round_num}")
    print(f"Кількість критичних ударів: {crit_count}")
    print(f"Загальна кількість ударів усіх героїв (Hero.total_hits): {Hero.total_hits}")


if __name__ == "__main__":
    test_enemy = Enemy("Скелет", hp=50, max_hp=50, attack=10)
    print("Перевірка __repr__ для Enemy:", repr(test_enemy))

    for run_idx in range(1, 4):
        hero = Hero("Лицар", hp=100, max_hp=100, attack=16)
        enemy = Enemy("Дракон", hp=95, max_hp=95, attack=12)
        run_battle(hero, enemy, run_idx)

# Чому HP захищений через @property і що б сталося без цього:
# Через @property та сеттер @hp.setter ми контролюємо зміну здоров'я персонажа
# і не даємо йому вийти за допустимі межі (наприклад, опуститися нижче 0 або
# перевищити максимальне HP). Без цього будь-який код міг би записати
# hero.hp = -500 або hero.hp = 999999 напряму — через це зламалася б логіка
# перевірки смерті, лікування, підрахунку шкоди та відображення стану бійців.