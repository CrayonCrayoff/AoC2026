
def parse_input() -> list[str|int]:
    # with open("day08test.txt") as f:
    with open("day08real.txt") as f:
        lines = f.read().splitlines()

    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) - 1
    length = int(lines[2].split()[-1])

    return [seed, start, length]


def solve(seed: str, start: int, length: int) -> str:
    left, chunk_len = 0, 1

    while len(seed) < start + length:
        chunk = seed[left:left+chunk_len]
        reversed_chunk = chunk[::-1]
        seed += reversed_chunk

        left += 1
        chunk_len += 1

    return seed[start:start+length]

def main() -> None:
    puzzle_input = parse_input()
    print(solve(*puzzle_input))


if __name__ == "__main__":
    main()
