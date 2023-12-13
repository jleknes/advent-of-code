def read_input():
    with open(0, "r") as file:
        content = file.read()
    return [grid.split() for grid in content.split("\n\n")]


HORIZONTAL = 0
VERTICAL = 1


def test_mirror(grid, i, direction):
    if direction == HORIZONTAL:
        for j in range(i + 1):
            if i + j + 1 < len(grid):
                if i + j + 1 < len(grid) and (grid[i - j] != grid[i + j + 1]):
                    return False
        return True
    if direction == VERTICAL:
        for j in range(i + 1):
            if i + j + 1 < len(grid[0]):
                column1 = "".join([row[i - j] for row in grid])
                column2 = "".join([row[i + j + 1] for row in grid])
                if column1 != column2:
                    return False
        return True


def flip_element(grid, row_index, col_index):
    new_grid = [list(row) for row in grid]
    new_grid[row_index][col_index] = (
        "#" if new_grid[row_index][col_index] == "." else "."
    )
    return new_grid


def print_grid(grid):
    for row in grid:
        print("".join(row))
    print()


def find_mirror(grid, ignore_index=-1, ignore_direction=-1):
    for i in range(len(grid) - 1):
        if test_mirror(grid, i, HORIZONTAL) and not (
            ignore_index == i + 1 and ignore_direction == HORIZONTAL
        ):
            return (i + 1, HORIZONTAL)
    for i in range(len(grid[0]) - 1):
        if test_mirror(grid, i, VERTICAL) and not (
            ignore_index == i + 1 and ignore_direction == VERTICAL
        ):
            return (i + 1, VERTICAL)
    return 0, HORIZONTAL


def part_two(grids):
    sum = 0
    for grid in grids:
        ignore_index, ignore_direction = find_mirror(grid)
        found = False
        for i, row in enumerate(grid):
            for j, value in enumerate(row):
                new_grid = flip_element(grid, i, j)
                mirror_value, direction = find_mirror(
                    new_grid, ignore_index, ignore_direction
                )
                if mirror_value != 0:
                    if direction == HORIZONTAL:
                        sum += (mirror_value) * 100
                    else:
                        sum += mirror_value
                    found = True
                    break
            if found:
                break
    print(sum)


def score(grids):
    sum = 0
    for grid in grids:
        mirror_value, direction = find_mirror(grid)
        if direction == HORIZONTAL:
            sum += (mirror_value) * 100
        else:
            sum += mirror_value
    return sum


def part_one(grids):
    print(score(grids))


grids = read_input()
part_one(grids)
part_two(grids)
