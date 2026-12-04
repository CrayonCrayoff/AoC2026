def parse_input() -> list[str]:
    # with open("day04test1.txt") as f:
    # with open("day04test2.txt") as f:
    with open("day04real.txt") as f:
        return f.read().splitlines()


def is_valid_sequence(barcode, sequence) -> bool:
    sequence_len = len(sequence)
    if sequence_len == 0:
        return False

    for i in range(sequence_len):
        seq_char = sequence[i]
        for j in range(i, len(barcode), sequence_len):
            if barcode[j] != "?" and barcode[j] != seq_char:
                if seq_char == "?":
                    seq_char = barcode[j]
                else:
                    return False

    return True


def solve(puzzle_input: list[str]) -> int:
    barcode = "".join(puzzle_input)

    sequence = []

    for i in range(len(barcode)):
        if is_valid_sequence(barcode, sequence):
            return len(sequence)
        sequence.append(barcode[i])

    return -1  # should be unreachable


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))

if __name__ == "__main__":
    main()
