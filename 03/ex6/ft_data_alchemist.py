#!/usr/bin/env python3

import random


def main() -> int:
    print("=== Game Data Alchemist ===\n")

    # Initial list
    players: list[str] = [
        "D", "david", "kiwi", "lucy", "maine",
        "rebecca", "Roman", "Talia", "Weak",
    ]
    print(f"Initial list of players: {players}\n")

    # Capitalize all names
    all_capitalized = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {all_capitalized}")

    # Only capitalized names
    only_capitalized = [p for p in players if p.istitle()]
    print(f"New list with capitalized names only: {only_capitalized}\n")

    # Player scores dictionary
    player_scores = {p: random.randrange(1000) for p in all_capitalized}
    print(f"Player scores dictionary: {player_scores}")

    return 0


if __name__ == "__main__":
    main()
