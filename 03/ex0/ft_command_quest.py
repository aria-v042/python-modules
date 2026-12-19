#!/usr/bin/env python3

import sys


def main() -> int:
    print("=== Command Quest ===")
    av = sys.argv
    ac = len(av)

    # Display program name
    print(f"Program name: {av[0]}")

    # Display arguments received
    if (ac > 1):
        print(f"Arguments received: {ac - 1}")
        i = 0
        for arg in av[1:]:
            i += 1
            print(f"Argument {i}: {arg}")
    else:
        print("No arguments provided!")

    # Display total arguments
    print(f"Total arguments: {ac}")
    return 0


if __name__ == "__main__":
    main()
