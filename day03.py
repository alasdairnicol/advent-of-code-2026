#!/usr/bin/env python
import itertools

type Point = tuple[int, int]
type Grid = set[Point]


def make_grid(lines: list[str]) -> Grid:
    return {
        (x, y) for y, row in enumerate(lines) for x, val in enumerate(row) if val == "#"
    }


def is_square(grid: Grid, a: Point, b: Point) -> bool:
    if a[1] != b[1]:
        # only want horizontal lines
        return False
    distance = abs(a[0] - b[0])
    return (a[0], a[1] + distance) in grid and (b[0], b[1] + distance) in grid


def is_square_part_2(grid: Grid, a: Point, b: Point) -> bool:
    a, b = sorted([a, b])
    if a[1] < b[1]:
        # we want a to be level or below b
        # print("first return")
        return False
    if a[0] == b[0]:
        # don't want vertical lines
        # print("second return")
        return False
    i = b[0] - a[0]
    j = b[1] - a[1]
    # print(i, j)
    # print((a[0] - j, a[1] + i),(b[0] - j, b[1] + i))
    return (a[0] - j, a[1] + i) in grid and (b[0] - j, b[1] + i) in grid


def do_part_1(grid: Grid) -> int:
    return sum(is_square(grid, a, b) for a, b in itertools.combinations(grid, 2))


def do_part_2(grid: Grid) -> int:
    return sum(is_square_part_2(grid, a, b) for a, b in itertools.combinations(grid, 2))


def main() -> None:
    lines = read_input()
    grid = make_grid(lines)

    part_1 = do_part_1(grid)
    print(f"{part_1=}")

    part_2 = do_part_2(grid)
    print(f"{part_2=}")


def read_input() -> list[str]:
    with open("day03.txt") as f:
        return f.readlines()


if __name__ == "__main__":
    main()
