
def parse_input() -> list[str]:
    # with open("day03test.txt") as f:
    with open("day03real.txt") as f:
        return f.read().splitlines()

def count_squares_from_coord(grid: list[str], seen_trees: list[tuple[int,int]], top_right: tuple[int,int]) -> int:
    count_of_squares = 0

    if top_right[1] == 0:
        # early return because top_right can't be part of a square if it's on the left edge
        return count_of_squares

    len_rows = len(grid)
    len_cols = len(grid[0])

    # iterate over previously seen trees, pairing with top_right makes the top line of a potential square
    for top_left in seen_trees:
        if top_left[1] >= top_right[1]:
            # if top_left coordinate is directly above or to the right of top_right, we've already used it in a
            # previous call as the top right coordinate. This check prevents double counting squares by only
            # considering coordinates as a top_left corner if they're actually to the top left of top_right.
            continue

        # find the difference between top_left and top_right row and col positions
        row_offset = top_right[1] - top_left[1]
        col_offset = top_right[0] - top_left[0]

        # use these offsets to calculate the other two corner coordinates
        bottom_left = top_left[0] + row_offset, top_left[1] - col_offset
        bottom_right = top_right[0] + row_offset, top_right[1] - col_offset

        # check if coordinates are in bounds, as well as trees
        if not (0 <= bottom_left[0] < len_rows and 0 <= bottom_left[1] < len_cols):
            continue
        if not grid[bottom_left[0]][bottom_left[1]] == "#":
            continue
        if not (0 <= bottom_right[0] < len_rows and 0 <= bottom_left[1] < len_cols):
            continue
        if not grid[bottom_right[0]][bottom_right[1]] == "#":
            continue

        count_of_squares += 1
    return count_of_squares


def solve(grid: list[str]) -> int:
    seen_squares = 0

    seen_trees = []

    num_rows = len(grid)
    num_cols = len(grid[0])

    # scan for trees to use as the potential top right corner of a square
    for row in range(num_rows - 1):
        for col in range(num_cols):
            if grid[row][col] == "#":
                seen_squares += count_squares_from_coord(grid, seen_trees,(row, col))
                # record found trees to use as potential top left corners later
                seen_trees.append((row, col))

    return seen_squares


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))

if __name__ == "__main__":
    main()
