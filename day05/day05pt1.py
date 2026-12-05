from collections import deque


def parse_input() -> list[str]:
    # with open("day05test.txt") as f:
    with open("day05real.txt") as f:
        return [x[1:len(x)-1] for x in f.read().splitlines()[0].split()]


def calculate_result(buttons: list[str]) -> int:
    output = "0"

    for button in buttons:
        if len(button) == 1:  # button of type [A]
            if output == "0":
                output = button
            else:
                output += button
        elif button[0] == "*":  # button of type [*A]
            output = int(output)
            mult = int(button[1:])
            output = str(output * mult)
        elif button[0] == "/":  # button of type [/A]
            output = int(output)
            divisor = int(button[1:])
            output = str(output // divisor)
        elif button[1] == "-":  # button of type [A->B]
            a = button[0]
            b = button[-1]
            output = output.replace(a, b)
        elif button == "oct":  # button of type [oct]
            output = str(oct(int(output)))[2:]  # str(oct(int(xyz))) gives back 0oxyz
        elif button == "bksp":  # button of type [bksp]
            output = output[:-1]
            if not output:
                output = "0"

    return int(output)


def solve(buttons: list[str]) -> int:
    possible_sums = set()

    # BFS to generate all possible button combinations of length <= 3
    queue = deque([[x] for x in buttons])
    while queue:
        curr_button_sequence = queue.popleft()
        curr_result = calculate_result(curr_button_sequence)
        possible_sums.add(curr_result)

        if len(curr_button_sequence) == 3:
            continue

        for button in buttons:
            queue.append(curr_button_sequence + [button])

    return sum(possible_sums)


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))


if __name__ == "__main__":
    main()
