import fileinput


def read_input():
    # read grid
    grid = []
    for line in fileinput.input():
        grid.append(list(line.strip()))
    return grid


def part_one(grid):
    sum = 0
    for col in range(len(grid[0])):
        stone_pos = len(grid) + 1
        for row in range(len(grid)):
            if grid[row][col] in "#":
                stone_pos = len(grid) - row
            if grid[row][col] in "O":
                stone_pos -= 1
                sum += stone_pos
    print(sum)


grid = read_input()
print(grid)
part_one(grid)
