#!/usr/bin/env python3

import random

# Disco Elysium achievement sample
ACHIEVEMENTS = {
        "Avowed Inframaterialist",
        "Baddest Brow in Town",
        "Baddest Hustler In The Neoliberal Hood",
        "Biggest Communism Builder",
        # "Cause a Shitstorm",
        "Committee of la Responsabilité",
        "Enemy Of The Physical Realm",
        "Gluten-Free Topping Pie",
        "Goodest Of The Good Cops",
        # "Hyperstellar Law Official",
        "Il Coppo Del'Arte!",
        # "Leopard Mindset",
        "Literally The Sorriest Cop On Earth",
        "Looks Like Progress",
        # "Massive Torque Dork",
        "Networthy Individual",
        # "Old Flame",
        "Palerunner",
        # "Priceless Facade",
        # "Real Musor",
        "Spectres of Hope",
        "The Figurines Won't Win Her Back",
        # "The Icebreaker",
        # "The Opener Of The Eighth Seal",
        "The World's Most Laughable Centrist",
        "Truly Rabid \"Traditionalist\"",
        # "True Detective",
        # "Wheel of Pleasure and Light",
}


def gen_player_achievements() -> set[str]:
    player_achievement_count = random.randint(0, len(ACHIEVEMENTS))
    player_achievements = set(random.sample(ACHIEVEMENTS,
                                            player_achievement_count))

    return player_achievements


def main() -> int:
    print("=== Achievement Tracker System ===")

    players = [
        "David", "Lucy",
        "Rebecca", "Kiwi",
        # "Maine",
    ]
    player_data = [(p, gen_player_achievements()) for p in players]

    # Display each player's achievements
    print("~~~ Player Achievements ~~~\n")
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
    common = set(acquired)
    for _, achievements in player_data:
        common = common.intersection(achievements)
    print(f"Common achievements: {common}\n")

    # Display unique achievements per player
    print("\n~~~ Unique Achievements ~~~\n")
    for player, achievements in player_data:
        unique = set(achievements)
        for p_cmp, a_cmp, in player_data:
            if p_cmp != player:
                unique = unique.difference(a_cmp)
        print(f"Only {player} has: {unique}\n")

    # Display missing achievements per player
    print("\n~~~ Missing Achievements ~~~\n")
    for player, achievements in player_data:
        missing = ACHIEVEMENTS.difference(achievements)
        print(f"{player} is missing: {missing}\n")

    return 0


if __name__ == "__main__":
    main()
