import fileinput, time

NORTH, WEST, SOUTH, EAST = 0, 1, 2, 3


def read_input():
    return [list(line.strip()) for line in fileinput.input()]


def part_one(grid):
    print(score(spin(grid, NORTH)))


def score(grid):
    return sum(
        len(grid) - row for row, line in enumerate(grid) for cell in line if cell in "O"
    )


def spin(grid, direction):
    new_grid = [["" for _ in range(len(grid[0]))] for _ in range(len(grid))]
    if direction == NORTH:
        for col in range(len(grid[0])):
            stone_pos = -1
            for row in range(len(grid)):
                if grid[row][col] == "O":
                    stone_pos += 1
                    new_grid[stone_pos][col] = "O"
                    if stone_pos != row:
                        new_grid[row][col] = "."
                    # print(col, row, stone_pos)
                elif grid[row][col] == "#":
                    stone_pos = row
                    new_grid[row][col] = "#"
                else:
                    new_grid[row][col] = "."
    if direction == SOUTH:
        for col in range(len(grid[0])):
            stone_pos = len(grid[0])
            for row in range(len(grid) - 1, -1, -1):
                if grid[row][col] == "O":
                    stone_pos -= 1
                    new_grid[stone_pos][col] = "O"
                    if stone_pos != row:
                        new_grid[row][col] = "."
                    # print(col, row, stone_pos)
                elif grid[row][col] == "#":
                    stone_pos = row
                    new_grid[row][col] = "#"
                else:
                    new_grid[row][col] = "."
    if direction == EAST:
        for row in range(len(grid)):
            stone_pos = len(grid[0])
            for col in range(len(grid[0]) - 1, -1, -1):
                if grid[row][col] == "O":
                    stone_pos -= 1
                    new_grid[row][stone_pos] = "O"
                    if stone_pos != col:
                        new_grid[row][col] = "."
                    # print(row, col, stone_pos)
                elif grid[row][col] == "#":
                    stone_pos = col
                    new_grid[row][col] = "#"
                else:
                    new_grid[row][col] = "."
    if direction == WEST:
        for row in range(len(grid)):
            stone_pos = -1
            for col in range(len(grid[0])):
                if grid[row][col] == "O":
                    stone_pos += 1
                    new_grid[row][stone_pos] = "O"
                    if stone_pos != col:
                        new_grid[row][col] = "."
                    # print(row, col, stone_pos)
                elif grid[row][col] == "#":
                    stone_pos = col
                    new_grid[row][col] = "#"
                else:
                    new_grid[row][col] = "."
    return new_grid


def print_grid(grid):
    for row in grid:
        print("".join(row))
    print()


def part_two(grid):
    cycles = 200
    new_grid = grid
    start_time = time.time()
    grids = []
    grids.append(grid)

    for i in range(1, cycles):
        new_grid = spin(new_grid, NORTH)
        new_grid = spin(new_grid, WEST)
        new_grid = spin(new_grid, SOUTH)
        new_grid = spin(new_grid, EAST)
        if i % 1000 == 0:
            print(i)
            print(f"--- {(time.time() - start_time)} seconds ---")
            start_time = time.time()

        if new_grid in grids:
            cycle_start = grids.index(new_grid)
            cycle_length = i - cycle_start
            break
        grids.append(new_grid)
    print("cycle_start, cycle_length", cycle_start, cycle_length)
    print(1000000000 % cycle_length)
    end_grid_index = 1000000000 % cycle_length
    while end_grid_index < cycle_start:
        end_grid_index += cycle_length
    print("end_grid_index", end_grid_index)
    print(score(grids[end_grid_index]))


grid = read_input()
print(grid)
part_one(grid)
part_two(grid)
