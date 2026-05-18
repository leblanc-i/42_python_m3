import random

PLAYERS_NAMES: list[str] = [
    'Alice',
    'bob',
    'Charlie',
    'dylan',
    'Emma',
    'Gregory',
    'john',
    'kevin',
    'Liam'
]


def all_capitalize(lst: list[str]) -> list[str]:
    return [name.capitalize() for name in lst]


def only_capitalize(lst: list[str]) -> list[str]:
    return [name for name in lst if name == name.capitalize()]


def display() -> None:
    print("=== Game Data Alchemist ===\n")

    print(f"Initial list of players: {PLAYERS_NAMES}")

    all_capital_list: list[str] = all_capitalize(PLAYERS_NAMES)
    print(f"New list with all names capitalized: {all_capital_list}")

    only_capitalize_list: list[str] = only_capitalize(PLAYERS_NAMES)
    print(f"New list of capitalized names only: {only_capitalize_list}\n")

    score_dict: dict[str, int] = {
        name: random.randint(54, 907) for name in all_capital_list
    }
    print(f"Score dict: {score_dict}")

    score_average: float = round(
        sum(score_dict.values()) / len(score_dict), 2
    )
    print(f"Score average is {score_average}")

    high_score: dict[str, int] = {
        name: value
        for name, value in score_dict.items() if value > score_average
    }
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    display()
