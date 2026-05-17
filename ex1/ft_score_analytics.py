import sys


def display_analytics() -> None:
    print("=== Player Score Analytics ===")

    args = []

    for i in range(1, len(sys.argv)):

        try:
            args += [int(sys.argv[i])]

        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")

    if (len(args) == 0):
        print(
             f"No scores provided. Usage: python3 "
             f"{sys.argv[0]} <score1> <score2> ..."
        )

    else:
        print(f"Scores processed: {args}")
        print(f"Total players: {len(args)}")
        print(f"Total score: {sum(args)}")
        print(f"Average score: {sum(args) / len(args)}")
        print(f"High score: {max(args)}")
        print(f"Low score: {min(args)}")
        print(f"Score range: {max(args) - min(args)}")


if __name__ == "__main__":
    display_analytics()
