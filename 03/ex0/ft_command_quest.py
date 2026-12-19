#!/usr/bin/env python3

import sys


def main() -> int:
    print("=== Command Quest ===")

    # Display program name
    argv = sys.argv
    print(f"Program name: {argv[0]}")

    # Display arguments received
    argc = len(argv)
    if (argc > 1):
        print(f"Arguments received: {argc - 1}")
        i = 1
        while i < argc:
            print(f"Argument {i}: {argv[i]}")
            i += 1
    else:
        print("No arguments provided!")

    # Display total arguments
    print(f"Total arguments: {argc}")
    return 0


if __name__ == "__main__":
    main()
