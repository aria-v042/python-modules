#!/usr/bin/env python3

import typing
import random

PLAYERS: list[str] = [
    "1R-ONC-LAD", "Adam", "Avida", "B@d", "Becca", "Capri", "David",
    "Doc", "Dorio", "Evie", "Falco", "Faraday", "Gloria", "Hanako",
    "Isis", "Jackie", "Johnny", "Kiwi", "Lucy", "Maine", "Mike",
    "Nini", "Output", "Panam", "Pilar", "Rebecca", "Roman", "Saburo",
    "Sasha", "Solomon", "Talia", "Tanaka", "T-Bug", "Ulyanov", "V",
    "Wakako", "Weak", "Xochi", "Yuri", "Ziggy",
]

ACTIONS: list[str] = [
    "doing biz with an info bro", "viewing a braindance", "chippin in",
    "scrolling a BD", "spending eddies on combat drugs",
    "chopping a credchip", "chunking some kibble", "outrunning badges",
    "experiencing cyberpsychosis", "enjoying some downtime",
    "implanting chrome", "flatlining corpos", "flicking a shady XBD",
    "ghosting off", "chillin with edgerunners", "kleppin datashards",
    "zeroing badges", "closing a contract", "flatlining badges",
    "providing COMINT for a solo", "dying of the measles",
    "running IAs with a team", "exchanging info on a BBS",
    "dodging daemons on the Net", "deep diving into the Net",
    "dwelling on the Net", "logging out to the meatspace",
    "outmanouvering ICE", "doing what netrunners do",
    "escaping from R.A.B.I.D.S.", "netrunning the Old NET",
    "clashing with Maelstrom", "zeroing some Tyger Claws",
    "raiding a Militech armory", "climbing to the top of Arasaka Tower",
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(events: list[tuple[str, str]]
                  ) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        yield events.pop(index)


def main() -> int:
    print("=== Game Data Stream Processor ===\n")

    # Create data stream to get events
    data_stream = gen_event()

    # Generate and display 1000 events
    for i in range(1000):
        event: tuple[str, str] = next(data_stream)
        print(f"Event {i}: {event[0]} is {event[1]}")
    print()

    # Create list of 10 events
    events_list: list[tuple[str, str]] = []
    for i in range(10):
        events_list.append(next(data_stream))
    print(f"Built list of 10 events: {events_list}\n")

    # Consume and display events from list
    for e in consume_event(events_list):
        print(f"Pop event from list: {e}")
        print(f"Remains in list: {events_list}\n")

    return 0


if __name__ == "__main__":
    main()
