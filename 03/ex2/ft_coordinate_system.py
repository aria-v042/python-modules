#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input: str = input("Enter new coordinates as floats in "
                                "format 'x,y,z': ")
        try:
            x, y, z = user_input.split(",")
        except Exception:
            print("Invalid syntax")
            continue

        coordinates = []
        try:
            for value in x, y, z:
                coordinates.append(float(value))
        except ValueError as e:
            print(f"Error on parameter '{value}': {e}")
            continue
        else:
            # Return coordinates as a tuple
            return (coordinates[0], coordinates[1], coordinates[2])


def main() -> int:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    first_tuple = get_player_pos()
    print(f"Got a first tuple: {first_tuple}")
    #todo
    return 0


if __name__ == "__main__":
    main()
