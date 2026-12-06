from collections import defaultdict


def parse_input() -> tuple[dict[int, list[int]], dict[int, tuple[int, int]], int]:
    # input_file = "day06test.txt"
    input_file = "day06real.txt"

    with open(input_file) as f:
        # convert input into an adjacency map
        adj_map: dict[int, list[int]] = defaultdict(list)
        for line in f.read().splitlines():
            line = line.split("-")
            a = int(line[0])
            b = [int(x) for x in line[1].split(",")]

            for node in b:
                adj_map[a].append(node)
                adj_map[node].append(a)

    # add fixed ID coordinate locations and the ID we need to find the location of
    if input_file == "day06test.txt":
        fixed_id_coords = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        target_id = 7
    else:
        fixed_id_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        target_id = 2026

    return adj_map, fixed_id_coords, target_id


def construct_grid(adj_map: dict[int, list[int]], corner_nodes: list[int]) -> list[list[int]]:
    # pick one of the corner nodes to start the grid construction
    grid = [[corner_nodes[0]]]

    # find its neighbors
    top_edge_node, left_edge_node = adj_map[corner_nodes[0]]
    seen_nodes = {corner_nodes[0]}

    # build top row of grid, keep going until we hit the top-right corner
    # top-right corner is the one that also has only 2 neighbors
    # all other intermediate edge nodes have 3 neighbors
    while len(adj_map[top_edge_node]) != 2:
        for neighbor in adj_map[top_edge_node]:
            # valid top row nodes have 2 or 3 neighbors
            if neighbor not in seen_nodes and len(adj_map[neighbor]) < 4:
                grid[0].append(top_edge_node)
                seen_nodes.add(top_edge_node)
                top_edge_node = neighbor
    grid[0].append(top_edge_node)

    len_col = len(grid[0])

    # same thing for the left edge
    while len(adj_map[left_edge_node]) != 2:
        grid.append([-1 for _ in range(len_col)])
        for neighbor in adj_map[left_edge_node]:
            if neighbor not in seen_nodes and len(adj_map[neighbor]) < 4:
                grid[-1][0] = left_edge_node
                seen_nodes.add(left_edge_node)
                left_edge_node = neighbor
    grid.append([-1 for _ in range(len_col)])
    grid[-1][0] = left_edge_node

    len_row = len(grid)

    # now that our top and left edges are constructed, we can fill in the rest of the grid, starting at coordinate 1,1
    for row in range(1, len_row):
        for col in range(1, len_col):
            # look up and left to find this coordinate's neighbors
            # for those two, find the two IDs they have in common
            # those two IDs are the IDs of the current coordinate and the one to its top-left
            # exclude the one to the top-left (we have that one already) to find the current coordinate's ID
            up = grid[row-1][col]
            left = grid[row][col-1]
            top_left = grid[row-1][col-1]
            common_neighbors = set(adj_map[up]).intersection(set(adj_map[left]))
            common_neighbors.remove(top_left)
            [curr] = common_neighbors
            grid[row][col] = curr

    return grid


def flip_coordinates_diagonally(curr_id_positions: dict[int, tuple[int, int]]) -> None:
    for key in curr_id_positions:
        new_col, new_row = curr_id_positions[key]
        curr_id_positions[key] = new_row, new_col


def flip_coordinates_horizontally(curr_id_positions: dict[int, tuple[int, int]], len_row: int) -> None:
    for key in curr_id_positions:
        old_row, old_col = curr_id_positions[key]
        new_col = len_row - old_col - 1
        curr_id_positions[key] = old_row, new_col


def is_correct_orientation(
        curr_id_positions: dict[int, tuple[int, int]],
        expected_offsets: dict[tuple[int, int], tuple[int, int]]
) -> bool:

    row1, col1 = curr_id_positions[1]
    row2, col2 = curr_id_positions[2]
    row3, col3 = curr_id_positions[3]

    row_offset_1_to_2, col_offset_1_to_2 = expected_offsets[(1, 2)]
    row_offset_1_to_3, col_offset_1_to_3 = expected_offsets[(1, 3)]
    row_offset_2_to_3, col_offset_2_to_3 = expected_offsets[(2, 3)]

    if row2 - row1 != row_offset_1_to_2 or col2 - col1 != col_offset_1_to_2:
        return False
    if row3 - row1 != row_offset_1_to_3 or col3 - col1 != col_offset_1_to_3:
        return False
    if row3 - row2 != row_offset_2_to_3 or col3 - col2 != col_offset_2_to_3:
        return False

    return True


def solve(adj_map: dict[int, list[int]], fixed_id_coords: dict[int, tuple[int, int]], target_id: int) -> tuple[int, int]:
    corner_nodes = [x for x in adj_map if len(adj_map[x]) == 2]

    grid = construct_grid(adj_map, corner_nodes)

    row1, col1 = fixed_id_coords[1]
    row2, col2 = fixed_id_coords[2]
    row3, col3 = fixed_id_coords[3]

    # calculate the offsets of where IDs 2 and 3 should be in relation to each other and ID 1
    expected_offsets = {
        (1, 2): (row2 - row1, col2 - col1),
        (1, 3): (row3 - row1, col3 - col1),
        (2, 3): (row3 - row2, col3 - col2)
    }

    # find the current coordinates of the fixed position IDs
    fixed_position_ids = [1, 2, 3, target_id]
    curr_id_positions = dict()

    len_row = len(grid)
    len_col = len(grid[0])

    for row in range(len_row):
        for col in range(len_col):
            if grid[row][col] in fixed_position_ids:
                curr_id_positions[grid[row][col]] = row, col

    # keep mirroring the grid diagonally and then horizontally until it is in the correct orientation
    # performing these two mirroring operations effectively rotates the grid by 90 degrees
    while True:
        if is_correct_orientation(curr_id_positions, expected_offsets):
            break
        flip_coordinates_diagonally(curr_id_positions)

        if is_correct_orientation(curr_id_positions, expected_offsets):
            break
        flip_coordinates_horizontally(curr_id_positions, len_row)

    # target_id is now in the correct position, but our grid is not of the right size, so our coordinates are off
    # adjust for the actual positions of the coordinates as presented by the puzzle
    row1, col1 = fixed_id_coords[1]
    curr_row1, curr_col1 = curr_id_positions[1]
    row_offset, col_offset = row1 - curr_row1, col1 - curr_col1

    target_row, target_col = curr_id_positions[target_id]

    return target_row + row_offset, target_col + col_offset


def main() -> None:
    puzzle_input = parse_input()
    print(solve(*puzzle_input))


if __name__ == "__main__":
    main()
