import fileinput


def read_input():
    return [list(line.strip()) for line in fileinput.input()]


# (dx, dy)
NORTH, WEST, SOUTH, EAST = (0, -1), (-1, 0), (0, 1), (1, 0)


def move(x, y, direction):
    return (x + direction[0], y + direction[1], direction)


mirrors = {
    ("/", SOUTH): WEST,
    ("/", NORTH): EAST,
    ("/", EAST): NORTH,
    ("/", WEST): SOUTH,
    ("\\", SOUTH): EAST,
    ("\\", NORTH): WEST,
    ("\\", EAST): SOUTH,
    ("\\", WEST): NORTH,
}


def energize(grid, x, y, direction):
    queue = [(x, y, direction)]
    visited = set()
    while queue:
        x, y, direction = queue.pop(0)

        if x < 0 or y < 0 or x >= len(grid[0]) or y >= len(grid):
            continue
        element = grid[y][x]
        if (x, y, direction) in visited:
            continue
        visited.add((x, y, direction))

        if element == "-" and (direction == NORTH or direction == SOUTH):
            queue.append(move(x, y, WEST))
            queue.append(move(x, y, EAST))
        elif element == "|" and (direction == EAST or direction == WEST):
            queue.append(move(x, y, NORTH))
            queue.append(move(x, y, SOUTH))
        elif (element, direction) in mirrors:
            queue.append(move(x, y, mirrors[(element, direction)]))
        else:
            queue.append(move(x, y, direction))
    return len({(x, y) for x, y, _ in visited})


def part_one(grid):
    print("part one:", energize(grid, 0, 0, EAST))


def part_two(grid):
    max_energy = 0
    for y in range(len(grid)):
        max_energy = max(max_energy, energize(grid, 0, y, EAST))
        max_energy = max(max_energy, energize(grid, len(grid[0]) - 1, y, WEST))
    for x in range(len(grid[0])):
        max_energy = max(max_energy, energize(grid, x, 0, SOUTH))
        max_energy = max(max_energy, energize(grid, x, len(grid) - 1, NORTH))
    print("part two:", max_energy)


grid = read_input()
part_one(grid)
part_two(grid)
