import math


def get_player_pos() -> tuple[float, float, float]:

    while True:

        coord_str: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        coords: list = coord_str.replace(" ", "").split(",")

        if len(coords) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(coords[0])
            y = float(coords[1])
            z = float(coords[2])
            return x, y, z

        except ValueError:
            for coord in coords:
                try:
                    float(coord)

                except ValueError as e:
                    print(f"Error on parameter '{coord}': {e}")
                    break


def distance_to_origin(pos: tuple[float, float, float]) -> float:

    x, y, z = pos
    return math.sqrt((x**2) + (y**2) + (z**2))


def distance_between(pos1: tuple[float, float, float],
                     pos2: tuple[float, float, float]) -> float:

    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def display_coordinates() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")

    c1 = get_player_pos()
    d1 = round(distance_to_origin(c1), 4)

    print(f"Got a first tuple: {c1}")
    print(f"It includes: X={c1[0]}, Y={c1[1]}, Z={c1[2]}")
    print(f"Distance to center: {d1}")

    print()
    print("Get a second set of coordinates")

    c2 = get_player_pos()
    d2 = round(distance_between(c1, c2), 4)

    print(f"Distance between the 2 sets of coordinates: {d2}")


if __name__ == "__main__":
    display_coordinates()
