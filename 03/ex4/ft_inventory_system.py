#!/usr/bin/env python3

import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for a in args:
        # Get key-value pair, validate input syntax
        key_value_pair = a.split(":")
        if len(key_value_pair) != 2:
            print(f"WARNING: Invalid parameter '{a}'")
            continue

        # Get item name
        item_name: str = key_value_pair[0]

        # Get quantity, validate input value
        try:
            quantity: int = int(key_value_pair[1])
        except ValueError as e:
            print(f"WARNING: Quantity error for '{item_name}': {e}")
            continue

        # Add item to inventory, validate non-redundant item
        if item_name in inventory:
            print(f"WARNING: Redundant item '{item_name}' - discarding")
        else:
            inventory[item_name] = quantity

    return inventory


def main() -> int:
    print("=== Inventory System Analysis ===")

    # Parse command-line parameters and get inventory
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    print()

    # Display inventory
    print(f"Got inventory: {inventory}")

    if len(inventory) > 0:
        # Item list
        item_list: list[str] = list(inventory)
        print(f"\nItem list: {item_list}")

        # Total item quantity
        total_quantity = sum(inventory.values())
        print(f"Total quantity of the {len(inventory)} item(s):"
              f" {total_quantity}\n")

        # Quantity percentage of each item
        for item in inventory:
            qty_percent = round((inventory[item] / total_quantity * 100), 1)
            print(f"Item '{item}' represents {qty_percent}%")
        print()

        # Most and least abundant item
        most = item_list[0]
        least = item_list[0]
        for item in inventory:
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item
        print(f"Item most abundant: {most} (x{inventory[most]})")
        print(f"Item least abundant: {least} (x{inventory[least]})")
        print()

    # New item
    inventory.update({"magic item": 1})
    print(f"Updated inventory: {inventory}")

    return 0


if __name__ == "__main__":
    main()
