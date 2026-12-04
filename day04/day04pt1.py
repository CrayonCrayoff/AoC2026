import math
from collections import deque

def parse_input() -> list[str]:
    # with open("day04test1.txt") as f:
    # with open("day04test2.txt") as f:
    with open("day04real.txt") as f:
        return f.read().splitlines()


def bfs(barcode: str, queue: deque[str]) -> int:
    while queue:
        sequence = queue.popleft()
        multiplier = math.ceil(len(barcode) / len(sequence))
        full_sequence = sequence * multiplier

        comparison = map(
            lambda x: x[1] == "?" or x[0] == x[1],
            zip(full_sequence, barcode)
        )

        if all(comparison):
            return len(sequence)

        for c in "roygbv":
            queue.append(sequence + c)

    return -1  # should be unreachable

def solve(puzzle_input: list[str]) -> int:
    required_instructions = 0

    for barcode in puzzle_input:
        if barcode[0] != "?":
            queue = deque([barcode[0]])
        else:
            queue = deque([c for c in "roygbv"])

        required_instructions += bfs(barcode, queue)

    return required_instructions


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))

if __name__ == "__main__":
    main()
