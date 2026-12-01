from collections import Counter
from functools import reduce


def parse_input() -> list[int]:
    # with open("../inputs/day01test.txt") as f:
    with open("../inputs/day01real.txt") as f:
        output = f.read()
    output = output.splitlines()
    output = map(lambda x: int(x), output)
    return list(output)


def solvept1(puzzle_input: list[int]) -> int:
    output = Counter(puzzle_input)
    output = output.items()
    output = sorted(output, key=lambda x: x[1], reverse=True)
    output = map(lambda x: x[0], output)
    output = list(output)
    output = output[:3]
    return reduce(lambda x, y: x * y, output)


def solvept2(puzzle_input: list[int]) -> int:
    output = Counter(puzzle_input)
    output = output.items()
    output = sorted(output, key=lambda x: x[1])
    output = map(lambda x: x[0], output)
    output = list(output)
    output = output[:3]
    return reduce(lambda x, y: x * y, output)


def main() -> None:
    print(solvept1(parse_input()))
    print(solvept2(parse_input()))

if __name__ == "__main__":
    main()
