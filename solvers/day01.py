def parse_input() -> list[int]:
    # with open("../inputs/day01test.txt") as f:
    with open("../inputs/day01real.txt") as f:
        return [int(line) for line in f.read().splitlines()]

def solvept1(puzzle_input: list[int]) -> int:
    freq_map = dict()

    for num in puzzle_input:
        freq_map[num] = freq_map.get(num, 0) + 1

    ranking = sorted(
        [(x[0], x[1]) for x in freq_map.items()],
        key = lambda x: x[1],
        reverse=True
    )

    output = 1

    for ID, _ in ranking[:3]:
        output *= ID

    return output

def solvept2(puzzle_input: list[int]) -> int:
    freq_map = dict()

    for num in puzzle_input:
        freq_map[num] = freq_map.get(num, 0) + 1

    ranking = sorted(
        [(x[0], x[1]) for x in freq_map.items()],
        key = lambda x: x[1],
    )

    output = 1

    for ID, _ in ranking[:3]:
        output *= ID

    return output

def main() -> None:
    puzzle_input = parse_input()
    print(solvept1(puzzle_input))
    print(solvept2(puzzle_input))

if __name__ == "__main__":
    main()
