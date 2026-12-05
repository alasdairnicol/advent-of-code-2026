#!/usr/bin/env python
from functools import partial
from typing import Callable

type Button = Callable[[int], int]


def append(value: int, digit: int) -> int:
    return value * 10 + digit


def multiply(value: int, digit: int) -> int:
    return value * digit


def divide(value: int, digit: int) -> int:
    return value // digit


def replace(value: int, old: int, new: int) -> int:
    return int(str(value).replace(str(old), str(new)))


def oct(value: int) -> int:
    out = []
    if value == 0:
        return 0
    while value:
        value, remainder = divmod(value, 8)
        out.append(remainder)
    return int("".join(str(o) for o in out[::-1]))


def backspace(value: int) -> int:
    return value // 10


def parse_button(input_str: str) -> Button:
    input_str = input_str[1:-1]
    if input_str[0] == "*":
        return partial(multiply, digit=int(input_str[1:]))
    elif input_str[0] == "/":
        return partial(divide, digit=int(input_str[1:]))
    elif "->" in input_str:
        old, new = input_str.split("->", maxsplit=1)
        return partial(replace, old=int(old), new=int(new))
    elif input_str == "oct":
        return oct
    elif input_str == "bksp":
        return backspace
    else:
        return partial(append, digit=int(input_str))


def make_buttons(line: str) -> list[Button]:
    return [parse_button(b) for b in line.split(" ")]


def do_part_1(buttons: list[Button]) -> int:
    seen = {0}
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                seen.add(b3(b2(b1(0))))
    return sum(seen)


def do_part_2(buttons: list[Button]) -> int:
    seen = set()
    queue = {0}
    while queue:
        val = queue.pop()
        seen.add(val)
        for button in buttons:
            new_val = button(val)
            if new_val not in seen and new_val < 10000:
                queue.add(new_val)
    return sum(seen)


def main() -> None:
    line = read_input()

    buttons = make_buttons(line)

    part_1 = do_part_1(buttons)
    print(f"{part_1=}")

    part_2 = do_part_2(buttons)
    print(f"{part_2=}")


def read_input() -> str:
    with open("day05.txt") as f:
        return f.read().strip()


if __name__ == "__main__":
    main()
