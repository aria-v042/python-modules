#!/usr/bin/env python3

import random


ACHIEVEMENTS = [
        # Disco Elysium achievement sample
        "Avowed Inframaterialist",
        "Baddest Brow in Town",
        "Baddest Hustler In The Neoliberal Hood",
        "Biggest Communism Builder",
        "Cause a Shitstorm",
        "Committee of la Responsabilité",
        "Enemy Of The Physical Realm",
        "Gluten-Free Topping Pie",
        "Goodest Of The Good Cops",
        "Hyperstellar Law Official",
        "Il Coppo Del'Arte!",
        "Leopard Mindset",
        "Literally The Sorriest Cop On Earth",
        "Looks Like Progress",
        "Massive Torque Dork",
        "Networthy Individual",
        "Old Flame",
        "Palerunner",
        "Priceless Facade",
        "Real Musor",
        "Spectres of Hope",
        "The Figurines Won't Win Her Back",
        "The Icebreaker",
        "The Opener Of The Eighth Seal",
        "The World's Most Laughable Centrist",
        "Truly Rabid \"Traditionalist\"",
        "True Detective",
        "Wheel of Pleasure and Light",
]


def gen_player_achievements() -> set[str]:
    player_achievement_count = random.randint(0, len(ACHIEVEMENTS))
    player_achievements = set(random.sample(ACHIEVEMENTS,
                                            player_achievement_count))

    return player_achievements


def main() -> int:
    print("=== Achievement Tracker System ===\n")

    players = [
        "David", "Lucy",
        "Rebecca", "Maine",
        "Kiwi",
    ]
    player_data = [(p, gen_player_achievements()) for p in players]

    # Display each player's achievements
    for player, achievements in player_data:
        print(f"Player {player}: {achievements}\n")

    # Display all achievements acquired by players
    acquired = set()
    for _, achievements in player_data:
        acquired = acquired.union(achievements)
    print(f"\nAll distinct achievements: {acquired}")

    # Display common achievements
    common = acquired
    for _, achievements in player_data:
        common = common.intersection(achievements)
    print(f"\nCommon achievements: {common}")

    # Display unique achievements
    #todo

    return 0


if __name__ == "__main__":
    main()
