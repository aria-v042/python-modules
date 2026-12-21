#!/usr/bin/env python3

import sys


def parse_scores(argv: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in argv[1:]:
        try:
            scores += [int(arg)]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    return scores


def main() -> int:
    print("=== Player Score Analytics ===")

    scores: list[int] = parse_scores(sys.argv)
    if (len(scores) == 0):
        print("No scores provided. Usage: python3 ft_score_analytics.py "
              "<score1> <score2> ...")
        return 1

    print("\nSCORES PROCESSED")
    print(scores)
    print("\n~~~~~~~~~~ ANALYTICS ~~~~~~~~~")
    print("Total players:", len(scores))
    print("Total score:", sum(scores))
    print("Average score:", sum(scores) / len(scores))
    print("High score:", max(scores))
    print("Low score:", min(scores))
    print("Score range:", max(scores) - min(scores))
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    return 0


if __name__ == "__main__":
    main()
