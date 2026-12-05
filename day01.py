#!/usr/bin/env python
import math
from collections import Counter


def do_part_1(counter: Counter) -> int:
    return math.prod(k for k, v in counter.most_common(3))


def do_part_2(counter: Counter) -> int:
    return math.prod(k for k, v in counter.most_common()[-3:])


def main() -> None:
    lines = read_input()
    counter = Counter(int(line) for line in lines)

    part_1 = do_part_1(counter)
    print(f"{part_1=}")

    part_2 = do_part_2(counter)
    print(f"{part_2=}")


def read_input() -> list[str]:
    with open("day01.txt") as f:
        return f.readlines()


if __name__ == "__main__":
    main()
