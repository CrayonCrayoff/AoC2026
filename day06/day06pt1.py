from collections import defaultdict


def parse_input() -> dict[int, list[int]]:
    # with open("day06test.txt") as f:
    with open("day06real.txt") as f:
        adj_map: dict[int, list[int]] = defaultdict(list)
        for line in f.read().splitlines():
            line = line.split("-")
            a = int(line[0])
            b = [int(x) for x in line[1].split(",")]

            for node in b:
                adj_map[a].append(node)
                adj_map[node].append(a)

        return adj_map


def solve(adj_map: dict[int, list[int]]) -> int:
    # initialize queue with the corner nodes (the nodes with the fewest connections)
    queue = [node for node in adj_map if len(adj_map[node]) == 2]
    visited_nodes = set()

    while queue:
        # count how many times each next_node is pointed at by an origin node
        next_node_count: dict[int, int] = defaultdict(int)
        for node in queue:
            for next_node in adj_map[node]:
                if not next_node in visited_nodes:
                    next_node_count[next_node] += 1

        # if a next_node is pointed at 4 times, that means the 4 BFS searches from the corners converged on this
        # node, which means it is the center node
        for next_node, count in next_node_count.items():
            if count == 4:
                return next_node

        visited_nodes.update(set(queue))
        queue = list(next_node_count.keys())

    return -1


def main() -> None:
    puzzle_input = parse_input()
    print(solve(puzzle_input))


if __name__ == "__main__":
    main()
