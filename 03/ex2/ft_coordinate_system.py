#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        # Ask user for input
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        # Split user input into 3 values
        input_coordinates = user_input.split(",")
        if len(input_coordinates) != 3:
            print("Invalid syntax")
            continue

        # Convert each coordinate to float
        coordinates: list[float] = []
        try:
            for value in input_coordinates:
                coordinates.append(float(value))
        except ValueError as e:
            print(f"Error on parameter '{value}': {e}")
            continue

        # Return coordinates as a tuple
        x, y, z = coordinates
        return (x, y, z)


def get_distance(pos1: tuple[float, float, float],
                 pos2: tuple[float, float, float]) -> float:
    distance: float = math.sqrt(
        (pos2[0]-pos1[0])**2
        + (pos2[1]-pos1[1])**2
        + (pos2[2]-pos1[2])**2
    )
    return round(distance, 4)


def main() -> int:
    print("=== Game Coordinate System ===")

    center = (0.0, 0.0, 0.0)
    try:
        # First set, distance to center
        print("\n~~~ 1st set of coordinates ~~~")
        pos1 = get_player_pos()
        print(f"><> Got a first tuple: {pos1}")
        print(f"><> It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
        print(f"><> Distance to center: {get_distance(center, pos1)}")

        # Second set, distance between sets
        print("\n~~~ 2nd set of coordinates ~~~")
        pos2 = get_player_pos()
        print("><> Distance between the 2 sets of coordinates:",
              f"{get_distance(pos1, pos2)}")

    # Handle user interruption
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Exiting...")
        return 1

    return 0


if __name__ == "__main__":
    main()
