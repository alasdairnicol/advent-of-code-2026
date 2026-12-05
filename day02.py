#!/usr/bin/env python
import itertools

colours = "roygbv"
colours_dict = {x: i for i, x in enumerate(colours)}
print(colours_dict)


def distance(x, y):
    return (
        delta
        if (delta := colours_dict[y] - colours_dict[x]) > 0
        else delta + len(colours_dict)
    )


def do_part_1(line: str) -> int:
    # prepend line with "r" because we start there
    return sum(distance(x, y) for x, y in itertools.pairwise("r" + line))


def do_part_2(line: str) -> int:
    unique_colours = set(line)
    # we get the longest path by staying on the same colour wherever possible
    total = (len(line) - len(unique_colours)) * len(colours)

    # but we also have one step to get to each colour for the first time
    colour = colours[0]
    while unique_colours:
        steps, colour = max((distance(colour, c), c) for c in unique_colours)
        unique_colours.remove(colour)
        total += steps

    return total


def main() -> None:
    line = read_input()

    part_1 = do_part_1(line)
    print(f"{part_1=}")

    part_2 = do_part_2(line)
    print(f"{part_2=}")


def read_input() -> str:
    with open("day02.txt") as f:
        return f.read().strip()


if __name__ == "__main__":
    main()
