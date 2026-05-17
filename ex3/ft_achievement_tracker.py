import random

ACHIEVEMENTS: list[str] = [
    'Crafting Genius',
    'Strategist',
    'World Savior',
    'Speed Runner',
    'Survivor',
    'Master Explorer',
    'Treasure Hunter',
    'Unstoppable',
    'First Steps',
    'Collector Supreme',
    'Untouchable',
    'Sharp Mind',
    'Boss Slayer'
]


def gen_player_achievements() -> set[str]:
    number: int = random.randint(5, len(ACHIEVEMENTS))
    return set(random.sample(ACHIEVEMENTS, number))


def display_achievements() -> None:
    print("=== Achievement Tracker System ===\n")

    players: list[str] = ['Alice', 'Bob', 'Charlie', 'Dylan']

    players_data: dict[str, set[str]] = {}

    for player in players:
        players_data[player] = gen_player_achievements()

    for player, achievements in players_data.items():
        print(f"Player {player}: {achievements}")
    print()

    all_sets: list[set[str]] = list(players_data.values())

    all_achievements: set[str] = set.union(*all_sets)
    print(f"All distinct achievements: {all_achievements}")

    print()

    common_achievements: set[str] = set.intersection(*all_sets)
    print(f"Common achievements: {common_achievements}\n")

    for player, player_set in players_data.items():

        others_sets: list[set[str]] = []

        for other, other_set in players_data.items():
            if player != other:
                others_sets.append(other_set)

        unique_achievement: set[str] = player_set.difference(*others_sets)
        print(f"Only {player} has: {unique_achievement}")
    print()

    for player, player_achievements in players_data.items():

        missing: set[str] = all_achievements - player_achievements
        print(f"{player} is missing: {missing}")


if __name__ == "__main__":
    display_achievements()
