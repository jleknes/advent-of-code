import fileinput

NORTH, WEST, SOUTH, EAST = 0, 1, 2, 3


def read_input():
    return [list(line.strip()) for line in fileinput.input()]


def part_one(grid):
    print(score(tilt(grid, NORTH)))


def score(grid):
    return sum(
        len(grid) - row for row, line in enumerate(grid) for cell in line if cell in "O"
    )


def tilt_north(grid):
    new_grid = [["" for _ in range(len(grid[0]))] for _ in range(len(grid))]
    for col in range(len(grid[0])):
        stone_pos = -1
        for row in range(len(grid)):
            if grid[row][col] == "O":
                stone_pos += 1
                new_grid[stone_pos][col] = "O"
                if stone_pos != row:
                    new_grid[row][col] = "."
            elif grid[row][col] == "#":
                stone_pos = row
                new_grid[row][col] = "#"
            else:
                new_grid[row][col] = "."
    return new_grid


def rotate_grid(grid):
    # Rotate grid 90 degrees clockwise
    return [list(row)[::-1] for row in zip(*grid)]


def tilt(grid, direction):
    if direction == NORTH:
        return tilt_north(grid)
    if direction == SOUTH:
        return rotate_grid(rotate_grid(tilt_north(rotate_grid(rotate_grid(grid)))))
    if direction == EAST:
        return rotate_grid(tilt_north(rotate_grid(rotate_grid(rotate_grid(grid)))))
    if direction == WEST:
        return rotate_grid(rotate_grid(rotate_grid(tilt_north(rotate_grid(grid)))))


def part_two(grid):
    cycles = 200
    new_grid = grid
    grids = []
    grids.append(grid)

    for i in range(1, cycles):
        for j in range(4):
            new_grid = tilt(new_grid, j)
        if new_grid in grids:
            cycle_start = grids.index(new_grid)
            cycle_length = i - cycle_start
            break
        grids.append(new_grid)
    end_grid_index = 1000000000 % cycle_length
    while end_grid_index < cycle_start:
        end_grid_index += cycle_length
    print(score(grids[end_grid_index]))


grid = read_input()
part_one(grid)
part_two(grid)
