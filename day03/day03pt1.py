
def parse_input() -> list[str]:
    # with open("day03test.txt") as f:
    with open("day03real.txt") as f:
        return f.read().splitlines()


def count_squares_from_coord(grid: list[str], top_left: tuple[int, int]) -> int:
    count_of_squares = 0

    len_rows = len(grid)
    len_cols = len(grid[0])

    start_row, start_col = top_left

    # scan diagonally (down and right) for the other corner
    row, col = start_row + 1, start_col + 1
    while row < len_rows and col < len_cols:
        # calculate the position of the other two potential corners
        bottom_right = grid[row][col]
        top_right = grid[start_row][col]
        bottom_left = grid[row][start_col]

        if bottom_right == "#" and top_right == "#" and bottom_left == "#":
            count_of_squares += 1

        row += 1
        col += 1

    return count_of_squares


def solve(grid: list[str]) -> int:
    count_of_squares = 0

    len_rows = len(grid)
    len_cols = len(grid[0])

    for row in range(len_rows-1):
        for col in range(len_cols):
            if grid[row][col] == "#":
                count_of_squares += count_squares_from_coord(grid, (row, col))

    return count_of_squares


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))

if __name__ == "__main__":
    main()
