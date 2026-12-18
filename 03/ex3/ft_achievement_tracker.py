#!/usr/bin/env python3

import random

# Disco Elysium achievement sample
ACHIEVEMENTS: set[str] = {
        "Avowed Inframaterialist",
        "Baddest Hustler In The Neoliberal Hood",
        "Biggest Communism Builder",
        "Cause a Shitstorm",
        "Committee of la Responsabilité",
        "Enemy Of The Physical Realm",
        "Expert Advanced Remote Viewer",
        "Gluten-Free Topping Pie",
        "Hyperstellar Law Official",
        "Il Coppo Del'Arte!",
        "Looks Like Progress",
        "Networthy Individual",
        "Old Flame",
        "Palerunner",
        "Spectres of Hope",
        "The Figurines Won't Win Her Back",
        "The Icebreaker",
        "The Lawbringer",
        "The World's Most Laughable Centrist",
        "Truly Rabid \"Traditionalist\"",
}
ACHIEVEMENT_LIST = list(ACHIEVEMENTS)


def gen_player_achievements() -> set[str]:
    player_achievement_count = random.randint(1, len(ACHIEVEMENT_LIST) - 1)
    player_achievements = set(random.sample(ACHIEVEMENT_LIST,
                                            player_achievement_count))
    return player_achievements


def main() -> int:
    print("=== Achievement Tracker System ===")

    players = [
        "David", "Lucy",
        "Rebecca", "Kiwi",
    ]
    player_data: list[tuple[str, set[str]]] = [
            (p, gen_player_achievements()) for p in players
    ]

    # Display each player's achievements
    print("\n~~~ Player Achievements ~~~\n")
    for player, achievements in player_data:
        print(f"{player}: {achievements}\n")

    # Display all achievements acquired by players
    print("\n~~~ Achievements Aquired ~~~\n")
    acquired: set[str] = set()
    for _, achievements in player_data:
        acquired = acquired.union(achievements)
    print(f"All distinct achievements: {acquired}\n")

    # Display common achievements
    print("\n~~~ Common Achievements ~~~\n")
    common: set[str] = acquired
    for _, achievements in player_data:
        common = common.intersection(achievements)
    print(f"Common achievements: {common}\n")

    # Display unique achievements per player
    print("\n~~~ Unique Achievements ~~~\n")
    for player, achievements in player_data:
        unique: set[str] = achievements
        for p_cmp, a_cmp, in player_data:
            if p_cmp != player:
                unique = unique.difference(a_cmp)
        print(f"Only {player} has: {unique}\n")

    # Display missing achievements per player
    print("\n~~~ Missing Achievements ~~~\n")
    for player, achievements in player_data:
        missing: set[str] = ACHIEVEMENTS.difference(achievements)
        print(f"{player} is missing: {missing}\n")

    return 0


if __name__ == "__main__":
    main()
