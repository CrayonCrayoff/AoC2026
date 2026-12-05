def parse_input() -> list[str]:
    # with open("day05test.txt") as f:
    with open("day05real.txt") as f:
        # extract middle part of buttons (without the square brackets)
        return [x[1:len(x)-1] for x in f.read().splitlines()[0].split()]


def perform_button_operation(display: str, button: str) -> str:
    if not button:
        pass
    elif len(button) == 1:  # button of type [A]
        if display == "0":
            display = button
        else:
            display += button
    elif button[0] == "*":  # button of type [*A]
        display = int(display)
        mult = int(button[1:])
        display = str(display * mult)
    elif button[0] == "/":  # button of type [/A]
        display = int(display)
        divisor = int(button[1:])
        display = str(display // divisor)
    elif button[1] == "-":  # button of type [A->B]
        a = button[0]
        b = button[-1]
        display = display.replace(a, b)
    elif button == "oct":  # button of type [oct]
        display = str(oct(int(display)))[2:]
    elif button == "bksp":  # button of type [bksp]
        display = display[:-1]
        if not display:
            display = "0"

    return display


def solve(puzzle_input: list[str]) -> int:
    possible_sums = set()

    # iterative DFS to calculate all possible unique results
    stack = ["0"]
    while stack:
        curr_display = stack.pop()
        if len(curr_display) > 4 or int(curr_display) in possible_sums:
            continue

        possible_sums.add(int(curr_display))

        for button in puzzle_input:
            next_display = perform_button_operation(curr_display, button)
            stack.append(next_display)

    return sum(possible_sums)


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))


if __name__ == "__main__":
    main()
