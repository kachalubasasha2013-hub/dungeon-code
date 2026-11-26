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
        """Завдає удару цілі. Повертає (завдана_шкода, чи_критичний)."""
        is_crit = random.random() < 0.20  # 20% шанс критичного удару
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


def run_battle(hero: Hero, enemy: Enemy) -> None:
    battle_log: list[str] = []
    round_num = 0
    crit_count = 0

    while hero.is_alive and enemy.is_alive:
        round_num += 1
        battle_log.append(f"--- Раунд {round_num} ---")

        dmg, is_crit = hero.hit(enemy)
        if is_crit:
            crit_count += 1
        crit_label = " [КРИТИЧНИЙ]" if is_crit else ""
        battle_log.append(f"{hero.name} б'є {enemy.name} на {dmg} шкоди{crit_label} (HP ворога: {enemy.hp})")

        if not enemy.is_alive:
            break

        e_dmg, e_crit = enemy.hit(hero)
        if e_crit:
            crit_count += 1
        e_crit_label = " [КРИТИЧНИЙ]" if e_crit else ""
        battle_log.append(f"{enemy.name} б'є {hero.name} на {e_dmg} шкоди{e_crit_label} (HP героя: {hero.hp})")

    print("\n=== ЖУРНАЛ БОЮ ===")
    for entry in battle_log:
        print(entry)

    print("\n=== СТАТИСТИКА ===")
    print(f"Кількість раундів: {round_num}")
    print(f"Кількість критичних ударів: {crit_count}")
    print(f"Усього ударів усіх героїв (Hero.total_hits): {Hero.total_hits}")


if __name__ == "__main__":
    hero = Hero("Артур", hp=100, max_hp=100, attack=18)
    enemy = Enemy("Гоблін-берсерк", hp=90, max_hp=90, attack=12)

    # Перевірка __repr__ для Enemy:
    print("Об'єкт ворога:", repr(enemy))

    run_battle(hero, enemy)