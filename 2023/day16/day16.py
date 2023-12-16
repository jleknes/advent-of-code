import fileinput


def read_input():
    return [list(line.strip()) for line in fileinput.input()]


NORTH, WEST, SOUTH, EAST = (0, -1), (-1, 0), (0, 1), (1, 0)


def energize(grid, x, y, direction):
    queue = [(x, y, direction)]
    visited = set()
    while queue:
        x, y, direction = queue.pop(0)

        if x < 0 or y < 0 or x >= len(grid[0]) or y >= len(grid):
            continue
        if (x, y, direction) in visited:
            continue
        visited.add((x, y, direction))
        if grid[y][x] == "-" and (direction == NORTH or direction == SOUTH):
            queue.append((x - 1, y, WEST))
            queue.append((x + 1, y, EAST))

        elif grid[y][x] == "|" and (direction == EAST or direction == WEST):
            queue.append((x, y - 1, NORTH))
            queue.append((x, y + 1, SOUTH))
        elif grid[y][x] == "/":
            if direction == SOUTH:
                queue.append((x - 1, y, WEST))
            elif direction == NORTH:
                queue.append((x + 1, y, EAST))
            elif direction == EAST:
                queue.append((x, y - 1, NORTH))
            elif direction == WEST:
                queue.append((x, y + 1, SOUTH))
        elif grid[y][x] == "\\":
            if direction == SOUTH:
                queue.append((x + 1, y, EAST))
            elif direction == NORTH:
                queue.append((x - 1, y, WEST))
            elif direction == EAST:
                queue.append((x, y + 1, SOUTH))
            elif direction == WEST:
                queue.append((x, y - 1, NORTH))

        else:
            queue.append((x + direction[0], y + direction[1], direction))
    return count_visited(grid, visited)


def part_one(grid):
    print(energize(grid, 0, 0, EAST))


def part_two(grid):
    max = 0
    for y in range(len(grid)):
        energy = energize(grid, 0, y, EAST)
        if energy > max:
            max = energy
        energy = energize(grid, len(grid[0]) - 1, y, WEST)
        if energy > max:
            max = energy

    for x in range(len(grid[0])):
        energy = energize(grid, x, 0, SOUTH)
        if energy > max:
            max = energy

        energy = energize(grid, x, len(grid) - 1, NORTH)
        if energy > max:
            max = energy
    print(max)


def count_visited(grid, visited):
    sum = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if (x, y, EAST) in visited:
                sum += 1
            elif (x, y, WEST) in visited:
                sum += 1
            elif (x, y, NORTH) in visited:
                sum += 1
            elif (x, y, SOUTH) in visited:
                sum += 1
    return sum


grid = read_input()
part_one(grid)
part_two(grid)
