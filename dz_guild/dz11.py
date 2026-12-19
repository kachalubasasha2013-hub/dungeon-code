class Hero:
    def __init__(self, name, level, hp, attack):
        self.name = name
        self.level = level
        self.hp = hp
        self.attack = attack

    def get_power(self):
        return self.level * 10 + self.attack * 3 + self.hp


class Boss:
    def __init__(self, name, level, hp, attack, reward):
        self.name = name
        self.level = level
        self.hp = hp
        self.attack = attack
        self.reward = reward

    def get_power(self):
        return self.level * 10 + self.attack * 3 + self.hp


heroes = [
    Hero("Мерлін", 20, 400, 185),
    Hero("Торін", 22, 500, 175),
    Hero("Артур", 19, 450, 110),
    Hero("Мертвий", 25, 0, 200),
]

alive = list(filter(lambda h: h.hp > 0, heroes))
team = sorted(alive, key=lambda h: h.get_power(), reverse=True)[:5]
team_power = sum(map(lambda h: h.get_power(), team))

boss = Boss("Чорний дракон", 25, 1000, 250, 2000)

difficulty = {
    "easy": lambda p: p * 0.7,
    "normal": lambda p: p * 1.0,
    "hard": lambda p: p * 1.5,
    "nightmare": lambda p: p * 2.0,
}

choice = input("Оберіть складність (easy / normal / hard / nightmare): ").strip().lower()
adjusted_power = difficulty.get(choice, difficulty["normal"])(boss.get_power())

print(f"Могутність боса: {adjusted_power:.1f} | Команда: {team_power}")
if team_power >= adjusted_power:
    print("Результат: Перемога!")
else:
    print("Результат: Поразка!")