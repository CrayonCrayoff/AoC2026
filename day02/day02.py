from collections import deque

def parse_input() -> list[str]:
    # with open("day02test.txt") as f:
    with open("day02real.txt") as f:
        return f.read().splitlines()


def solvept1(puzzle_input: str) -> int:
    path = deque(["o", "y", "g", "b", "v", "r"])

    steps = 0

    for c in puzzle_input:
        while c != path[0]:
            steps += 1
            path.rotate(-1)
        path.rotate(-1)
        steps += 1

    return steps


def solvept2(puzzle_input) -> int:
    freq_map = dict()

    for c in puzzle_input:
        freq_map[c] = freq_map.get(c, 0) + 1

    path = ["r", "o", "y", "g", "b", "v"]

    steps = freq_map.get("r", 0) * len(path)
    offset = 0

    for i in range(len(path)-1, 0, -1):
        if path[i] in freq_map:
            steps += i + offset
            steps += (freq_map[path[i]] - 1) * len(path)
            offset = len(path) - i

    return steps


def main() -> None:
    puzzle_input = parse_input()
    print(solvept1(puzzle_input[0]))
    print(solvept2(puzzle_input[0]))

if __name__ == "__main__":
    main()
