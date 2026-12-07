
def parse_input() -> list[str]:
    # with open("day07test.txt") as f:
    with open("day07real.txt") as f:
        return f.read().splitlines()


def solve(puzzle_input: list[str]) -> str:
    # record all instructions so we can look them up later
    instructions: dict[str, list[str]] = dict()
    for instr in puzzle_input:
        split_instr = instr.split()
        instructions[split_instr[0]] = split_instr[1:]

    positions: dict[str, tuple[int, int]] = dict()
    stack = ["SHOVEL"]
    while stack:
        # determine type of instruction
        pos = stack.pop()
        instr = instructions[pos]

        if instr[1] == "at":  # static instruction
            x, y = instr[2].split(",")
            positions[pos] = (int(x), int(y))
        elif instr[1] == "between":  # relative "middle" instruction
            left = instr[2]
            right = instr[4]

            if not positions.get(left) or not positions.get(right):
                stack.extend([pos, left, right])
                continue

            x1, y1 = positions[left]
            x2, y2 = positions[right]

            mid_x = abs(x1 - x2) // 2 + min(x1, x2)
            mid_y = abs(y1 - y2) // 2 + min(y1, y2)
            positions[pos] = (mid_x, mid_y)
        else:  # relative "from" instruction
            if not positions.get(instr[3]):
                stack.append(pos)
                stack.append(instr[3])
                continue
            x, y = positions[instr[3]]

            offset_x, offset_y = instr[1].split(",")
            dx = int(offset_x[1:])
            dy = int(offset_y[1:])
            if offset_x[0] == "-":
                dx *= -1
            if offset_y[0] == "-":
                dy *= -1

            positions[pos] = (x + dx, y + dy)

    x, y = positions["SHOVEL"]
    return f"{x},{y}"



def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))


if __name__ == "__main__":
    main()
