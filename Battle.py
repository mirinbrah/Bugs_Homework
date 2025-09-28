import random
import time


from Entity import Entity


def show_battle_results(hero, enemies):
    print("\n" + "=" * 30)
    print("БИТВА ОКОНЧЕНА!")
    if hero.is_alive():
        print(f"🏆 Грандиозная победа! {hero.name} одолел всех врагов!")
    else:
        print(f"Поражение... {hero.name} был сражен ордой жуков.")

    hero.show_status()
    for enemy in enemies:
        enemy.show_status()
    print("=" * 30 + "\n")


def battle():
    def get_living_enemies(enemy_list):
        return [enemy for enemy in enemy_list if enemy.is_alive()]

    print("НАЧИНАЕТСЯ БОЙ")

    hollow_knight = Entity("Полый Рыцарь", 150, 20)
    bugs = [
        Entity("Жук-воин №1", 40, 7),
        Entity("Жук-воин №2", 40, 7),
        Entity("Жук-стрелок №3", 30, 10)
    ]
    time.sleep(1)

    turn = 1
    while hollow_knight.is_alive() and any(bug.is_alive() for bug in bugs):
        print(f"\n--- Раунд {turn} ---")

        living_bugs = get_living_enemies(bugs)

        if living_bugs:
            target_bug = random.choice(living_bugs)
            hollow_knight.attack(target_bug)
            time.sleep(1)

        print("--- Ход жуков ---")
        for bug in living_bugs:
            if not bug.is_alive():
                continue

            if hollow_knight.is_alive():
                bug.attack(hollow_knight)
                time.sleep(1)
            else:
                break

        turn += 1

    show_battle_results(hollow_knight, bugs)


if __name__ == "__main__":
    battle()