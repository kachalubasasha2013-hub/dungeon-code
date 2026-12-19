import math


class Artifact:
    def __init__(self, name, attack_bonus, hp_bonus):
        self.name = name
        self.attack_bonus = attack_bonus
        self.hp_bonus = hp_bonus


class Hero:
    def __init__(self, name, level, hp, attack, gold, inventory=None):
        self.name = name
        self.level = level
        self.hp = hp
        self.attack = attack
        self.gold = gold
        self.inventory = inventory if inventory is not None else []

    def get_total_attack(self):
        return self.attack + sum(map(lambda a: a.attack_bonus, self.inventory))

    def get_total_hp(self):
        return self.hp + sum(map(lambda a: a.hp_bonus, self.inventory))

    def get_power(self):
        return self.level * 10 + self.get_total_attack() * 3 + self.get_total_hp()


class Boss:
    def __init__(self, name, level, hp, attack, reward):
        self.name = name
        self.level = level
        self.hp = hp
        self.attack = attack
        self.reward = reward

    def get_power(self):
        return self.level * 10 + self.attack * 3 + self.hp


bow = Artifact("Легендарний лук", 65, 0)
ring = Artifact("Перстень сили", 45, 20)
shield = Artifact("Драконів щит", 0, 80)

heroes = [
    Hero("Мерлін", 20, 400, 120, 100, [bow]),
    Hero("Торін", 22, 500, 130, 100, [ring]),
    Hero("Артур", 19, 450, 110, 100, [shield]),
    Hero("Ельза", 18, 350, 105, 100, [bow]),
    Hero("Бульба", 17, 320, 95, 100, [ring]),
    Hero("Мертвий", 25, 0, 200, 100, [bow]),
]

boss = Boss("Чорний дракон", 25, 1000, 250, 2000)

eligible = list(
    filter(
        lambda h: h.hp > 0
        and h.level >= 8
        and h.get_total_attack() >= 50
        and h.get_power() >= 300,
        heroes,
    )
)
team = sorted(eligible, key=lambda h: h.get_power(), reverse=True)[:5]

total_team_power = sum(map(lambda h: h.get_power(), team))
boss_power = boss.get_power()

print("Команда:", list(map(lambda h: (h.name, h.get_power()), team)))
print(f"Команда: {total_team_power} | Бос: {boss_power}")

if team and total_team_power >= boss_power:
    rewards = list(
        map(
            lambda h: (h.name, math.floor((h.get_power() / total_team_power) * boss.reward)),
            team,
        )
    )
    remainder = boss.reward - sum(map(lambda item: item[1], rewards))
    strongest = team[0].name
    rewards = list(
        map(
            lambda item: (item[0], item[1] + remainder) if item[0] == strongest else item,
            rewards,
        )
    )
    reward_map = dict(rewards)
    for hero in team:
        hero.gold += reward_map[hero.name]
    print("Перемога! Нагороди:", rewards)
else:
    print("Поразка або немає доступних героїв. Винагорода не нараховується.")