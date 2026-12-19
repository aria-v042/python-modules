#!/usr/bin/env python3

import sys


def parse_args(argv: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in argv[1:]:
        # Get key-value pair, validate input syntax
        key_value_pair = arg.split(":")
        if len(key_value_pair) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue

        # Get item name
        item_name: str = key_value_pair[0]

        # Get quantity, validate input value
        try:
            quantity: int = int(key_value_pair[1])
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue

        # Add item to inventory, validate non-redundant item
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
        else:
            inventory[item_name] = quantity

    return inventory


def main() -> int:
    print("=== Inventory System Analysis ===")

    # Parse command-line parameters and get inventory
    inventory: dict[str, int] = parse_args(sys.argv)

    # Display inventory
    print(f"Got inventory: {inventory}")

    if len(inventory) > 0:
        # Item list
        item_list: list[str] = list(inventory)
        print(f"Item list: {item_list}")

        # Total item quantity
        total_quantity = sum(inventory.values())
        print(f"Total quantity of the {len(inventory)} item(s):"
              f" {total_quantity}")

        # Quantity percentage of each item
        for item in inventory:
            qty_percent = round((inventory[item] / total_quantity * 100), 1)
            print(f"Item {item} represents {qty_percent}%")

        # Most and least abundant item
        most = item_list[0]
        least = item_list[0]
        for item in inventory:
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

    # New item
    inventory.update({"magic item": 1})
    print(f"Updated inventory: {inventory}")

    return 0


if __name__ == "__main__":
    main()
