import sys

args: list[str] = sys.argv[1:]


def parse_args() -> dict[str, int]:

    dico: dict[str, int] = {}

    for arg in args:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue

        key, value = arg.split(":", 1)

        try:
            quantity: int = int(value)

        except ValueError as e:
            print(f"Quantity error for '{key}': {e}")
            continue

        if key in dico:
            print(f"Redundant item '{key}' - discarding")
            continue

        dico[key] = quantity

    return dico


def find_max(dico: dict[str, int]) -> tuple[str | None, int]:

    if not dico:
        return None, 0

    items: list[tuple[str, int]] = list(dico.items())
    max_item, max_quantity = items[0]

    for key, value in items:

        if value > max_quantity:
            max_item = key
            max_quantity = value

    return max_item, max_quantity


def find_min(dico: dict[str, int]) -> tuple[str | None, int]:

    if not dico:
        return None, 0

    items: list[tuple[str, int]] = list(dico.items())
    min_item, min_quantity = items[0]

    for key, value in items:
        if value < min_quantity:
            min_item = key
            min_quantity = value

    return min_item, min_quantity


def display_inventory() -> None:
    print("=== Inventory System Analysis ===")

    inventory_data: dict[str, int] = parse_args()
    print(f"Got inventory: {inventory_data}")

    items: list[str] = list(inventory_data.keys())
    print(f"Item list: {items}")

    total_quantity: int = sum(inventory_data.values())
    print(f"Total quantity of the {len(items)} items: {total_quantity}")

    if total_quantity > 0:
        for item_name, quantity in inventory_data.items():
            item_percent: float = round((quantity / total_quantity) * 100, 1)
            print(f"Item {item_name} represents {item_percent}%")

    max_item, max_quantity = find_max(inventory_data)
    print(f"Item most abundant: {max_item} with quantity {max_quantity}")

    min_item, min_quantity = find_min(inventory_data)
    print(f"Item least abundant: {min_item} with quantity {min_quantity}")

    inventory_data.update({"magic_item": 1})
    print(f"Updated inventory: {inventory_data}")


if __name__ == "__main__":
    display_inventory()
