import fileinput


def read_input():
    grid = [line.strip() for line in fileinput.input()]
    starting_position = [
        (x, y)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char == "S"
    ][0]
    return grid, starting_position


# directions as tuples of (dy, dx)
NORTH = (-1, 0)
EAST = (0, 1)
SOUTH = (1, 0)
WEST = (0, -1)

directions = [NORTH, EAST, SOUTH, WEST]


def print_grid(grid, positions):
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if (x, y) in positions:
                print("O", end="")
            else:
                print(char, end="")
        print()


def possible_moves(grid, position):
    possible_moves = set()
    for direction in directions:
        dx, dy = direction
        new_x = position[0] + dx
        new_y = position[1] + dy
        if new_x > -1 and new_x < len(grid[0]) and new_y > -1 and new_y < len(grid):
            if grid[new_y][new_x] != "#":
                possible_moves.add((new_x, new_y))
    return possible_moves


def possible_positions(grid, points_to_move_from):
    points_to_move_to = set()
    while points_to_move_from:
        x, y = points_to_move_from.pop()
        points_to_move_to.update(possible_moves(grid, (x, y)))
    return points_to_move_to


def part_one(grid, starting_position):
    print(grid)
    print(starting_position)
    points_to_move_from = set()
    points_to_move_from.add(starting_position)
    points_to_move_to = set()
    for moves in range(0, 64):
        points_to_move_to = possible_positions(grid, points_to_move_from)
        points_to_move_from = points_to_move_to
        print(points_to_move_to)
        print(len(points_to_move_to))
        print_grid(grid, points_to_move_to)

    print(points_to_move_to)
    print(len(points_to_move_to))


grid, starting_position = read_input()
part_one(grid, starting_position)
