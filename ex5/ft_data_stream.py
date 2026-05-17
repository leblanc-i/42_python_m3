import typing
import random

PLAYERS = ["alice", "bob", "charlie", "dylan"]
ACTIONS = ["run", "eat", "sleep", "grab", "move", "climb", "swim", "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name: str = random.choice(PLAYERS)
        action: str = random.choice(ACTIONS)
        yield name, action


def consume_event(
        event_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:

    while event_list:
        index = random.randrange(len(event_list))
        yield event_list.pop(index)


def display() -> None:
    print("=== Game Data Stream Processor ===")

    gen = gen_event()
    for i in range(1000):
        name, action = next(gen)
        print(f"Event {i}: Player {name} did action {action}")

    tuple_list: list[tuple[str, str]] = []

    for _ in range(10):
        tuple_list.append(next(gen))

    print(f"Built list of {len(tuple_list)} events: {tuple_list}")

    for event in consume_event(tuple_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {tuple_list}")


if __name__ == "__main__":
    display()
