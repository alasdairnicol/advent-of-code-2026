#!/usr/bin/env python


def test_instruction_of_length(line: str, n: int) -> bool:
    """
    Test whether this line can be printed with an instruction of length n
    """
    groups = [set() for x in range(n)]
    for i, x in enumerate(line):
        if x == "?":
            continue
        groups[i % n].add(x)
    sizes = [len(x) for x in groups]
    return max(sizes) <= 1


def shortest_instructions(line):
    for n in range(1, len(line) + 1):
        if test_instruction_of_length(line, n):
            return n


def do_part_1(lines: list[str]) -> int:
    return sum(shortest_instructions(line) for line in lines)


def do_part_2(lines: list[str]) -> int:
    return shortest_instructions("".join(lines))


def main() -> None:
    lines = [line.strip() for line in read_input()]

    part_1 = do_part_1(lines)
    print(f"{part_1=}")

    part_2 = do_part_2(lines)
    print(f"{part_2=}")


def read_input() -> list[str]:
    with open("day04.txt") as f:
        return f.readlines()


if __name__ == "__main__":
    main()
