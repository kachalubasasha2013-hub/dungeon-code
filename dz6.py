import random


class Hero:
    def __init__(self, name: str, role: str, hp: int, attack: int):
        self.name = name
        self.role = role
        self._hp = hp
        self.attack = attack

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, value)

    def __str__(self) -> str:
        return f"{self.name} [{self.role}] | HP: {self.hp} | ATK: {self.attack}"


HERO_NAMES = [
    "Аріс",
    "Торін",
    "Ліра",
    "Даріан",
    "Ельвіра",
    "Каель",
    "Міра",
    "Рен",
    "Сола",
    "Вейн",
]

HERO_CLASSES = [
    {"role": "Воїн", "hp": (110, 150), "attack": (18, 26)},
    {"role": "Маг", "hp": (70, 95), "attack": (26, 36)},
    {"role": "Лучник", "hp": (85, 115), "attack": (22, 30)},
    {"role": "Паладин", "hp": (120, 160), "attack": (16, 24)},
]


def power(hero: Hero) -> int:
    """Рахує силу героя за формулою hp // 10 + attack * 2."""
    return hero.hp // 10 + hero.attack * 2


def best_hero(party: list[Hero]) -> Hero | None:
    """Повертає найсильнішого героя із загону."""
    if not party:
        return None
    return max(party, key=power)


def create_party(size: int = 5) -> list[Hero]:
    """Створює загін із 5 героїв із випадковими іменами та класами."""
    names = random.sample(HERO_NAMES, k=min(size, len(HERO_NAMES)))
    party = []
    for name in names:
        spec = random.choice(HERO_CLASSES)
        hp = random.randint(*spec["hp"])
        attack = random.randint(*spec["attack"])
        party.append(Hero(name=name, role=spec["role"], hp=hp, attack=attack))
    return party


def show_party(party: list[Hero]) -> None:
    """Виводить картки всіх героїв та найсильнішого героя з його силою."""
    print("=== Загін героїв ===")
    for idx, hero in enumerate(party, start=1):
        print(f"{idx}. {hero} | Сила: {power(hero)}")

    strongest = best_hero(party)
    print("\n=== Найсильніший герой ===")
    if strongest:
        print(f"{strongest} | Сила: {power(strongest)}")
    else:
        print("Загін порожній.")


if __name__ == "__main__":
    team = create_party(5)
    show_party(team)

# Функція power рахує силу героя за формулою hp // 10 + attack * 2, поєднуючи запас здоров'я та атаку.
# Я обрав саме таку формулу, бо сила атаки має більшу вагу для перемоги, а HP додає стабільний
# але помірний бонус без надмірної переваги повільних персонажів.