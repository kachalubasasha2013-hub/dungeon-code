import random

def log_action(tag):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"[{tag}] {func.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


class Hero:
    def __init__(self, name, hero_class, hp, attack):
        self.name = name
        self.hero_class = hero_class
        self.hp = hp
        self.attack = attack
        self.items = []
        self.wins = 0


class Boss:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.healed = False

    def drop(self):
        return random.choice(["Меч", "Сокира", "Зілля HP", "Еліксир"])


@log_action("fight")
def fight(hero, boss):
    while hero.hp > 0 and boss.hp > 0:
        boss.hp -= hero.attack
        if boss.hp <= 0:
            break
        if boss.hp < boss.max_hp * 0.5 and not boss.healed:
            boss.hp += 30
            boss.healed = True
        hero.hp -= boss.attack

    won = hero.hp > 0
    if won:
        hero.wins += 1
        hero.items.append(boss.drop())
    return won


def make_result(hero, defeated):
    best_item = hero.items[-1] if hero.items else "Немає"
    return {
        "name": hero.name,
        "class": hero.hero_class,
        "wins": hero.wins,
        "best_item": best_item,
        "defeated": defeated,
    }


heroes = [
    Hero("Артур", "Warrior", 150, 35),
    Hero("Ліра", "Mage", 130, 40),
    Hero("Тінь", "Rogue", 135, 38),
    Hero("Брам", "Paladin", 160, 32),
    Hero("Ельза", "Archer", 140, 36),
]

results = []
for i in range(5):
    hero = heroes[i]
    boss = Boss("Бос", 120, 20)
    won = fight(hero, boss)
    results.append(make_result(hero, won))

top = sorted(results, key=lambda r: r["wins"], reverse=True)
print("\nРейтинг:")
for r in top:
    print(r["name"], r["class"], "перемог:", r["wins"], "предмет:", r["best_item"])

class_count = {c: sum(1 for r in results if r["class"] == c) for c in {r["class"] for r in results}}
print("\nКласи:", class_count)


# RPG Battle Game v1.1

## Рейтинг героїв і статистика
#- Додано функцію `make_result(hero, defeated)` та вивід рейтингу через `sorted` + `lambda`.
#- Підрахунок кількості появ кожного класу героя зроблено через `dict comprehension`.

## Чому декоратор з параметром складніший
#Звичайний декоратор приймає функцію напряму (`def deco(func):`), а декоратор з параметром (`@log_action("fight")`) спочатку приймає параметр (`tag`), повертає внутрішній `decorator(func)`, і вже той повертає `wrapper`. Через це додається ще один рівень вкладеності, а виклики і метадані функції легше загубити без додаткової обгортки.

## Реліз v1.1
#- Додано гілку `feature-leaderboard`, Pull Request та тег `v1.1`.