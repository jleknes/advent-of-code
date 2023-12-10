import fileinput, math
import matplotlib.pyplot as plt


class bcolors:
    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKCYAN = "\033[96m"
    OKGREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"


def read_input():
    grid = []
    for line in fileinput.input():
        grid.append("." + line.strip() + ".")
    empty_line = "." * len(grid[0])
    grid.insert(0, empty_line)
    grid.append(empty_line)
    return grid


def bfs(grid, start_position):
    # directions as tuples of (dy, dx)
    NORTH = (-1, 0)
    EAST = (0, 1)
    SOUTH = (1, 0)
    WEST = (0, -1)
    position = start_position
    steps = 0

    # hard coded...
    # test
    position = (108, 112)
    direction = EAST
    dx, dy = (1, 0)
    # example 2
    # position = (5, 14)
    # dx, dy = (1, 0)
    # example 3
    # position = (1, 5)
    # dx, dy = (-1, 0)
    # example 4
    # position = (2, 3)
    # dx, dy = (1, 0)

    polygon = []
    main_loop = set()
    main_loop.add(start_position)
    polygon.append(start_position)
    # main_loop.add(start_position)
    while position != start_position or steps == 0:
        main_loop.add(position)
        if grid[position[0]][position[1]] not in "|-":
            polygon.append(position)
        if grid[position[0]][position[1]] == "L":
            if dy == 0:
                dy, dx = (-1, 0)
            else:
                dy, dx = (0, 1)
        elif grid[position[0]][position[1]] == "J":
            if dy == 0:
                dy, dx = (-1, 0)
            else:
                dy, dx = (0, -1)
        elif grid[position[0]][position[1]] == "F":
            if dy == 0:
                dy, dx = (1, 0)
            else:
                dy, dx = (0, 1)
        elif grid[position[0]][position[1]] == "7":
            if dy == 0:
                dy, dx = (1, 0)
            else:
                dy, dx = (0, -1)
        position = (position[0] + dy, position[1] + dx)

        steps += 1
    polygon.append(start_position)

    return steps, polygon, main_loop


def is_point_inside_polygon(point, polygon):
    y, x = point
    inside = False

    for i in range(len(polygon)):
        y1, x1 = polygon[i]
        y2, x2 = polygon[(i + 1) % len(polygon)]

        if y > min(y1, y2) and y <= max(y1, y2) and x <= max(x1, x2):
            if y1 != y2:
                xinters = (y - y1) * (x2 - x1) / (y2 - y1) + x1
            if x1 == x2 or x <= xinters:
                inside = not inside

    return inside


def part_two(grid, polygon, main_loop: set):
    dots = {}
    print("polygon:", polygon)
    sum = 0
    for y in range(1, len(grid) - 2):
        for x in range(1, len(grid[y]) - 1):
            if (y, x) not in main_loop and is_point_inside_polygon((y, x), polygon):
                sum += 1
                dots[(y, x)] = "I"
            else:
                dots[(y, x)] = "O"
    for y in range(1, len(grid) - 2):
        for x in range(1, len(grid[y]) - 1):
            if grid[y][x] == ".":
                print(f"{bcolors.WARNING}{dots[(y, x)]}{bcolors.ENDC}", end="")
            elif (y, x) in main_loop:
                print(f"{bcolors.OKGREEN}{grid[y][x]}{bcolors.ENDC}", end="")
            else:
                print(f"{grid[y][x]}", end="")
        print()

    print(sum)


def part_one(grid):
    print(grid)
    start_position = next(
        (x, y)
        for x, row in enumerate(grid)
        for y, char in enumerate(row)
        if char == "S"
    )
    print("start_position", start_position)

    steps, polygon, main_loop = bfs(grid, start_position)
    print("part one:", math.ceil(steps / 2))
    return polygon, main_loop


grid = read_input()
for line in grid:
    print(line)
polygon, main_loop = part_one(grid)

ys, xs = zip(*polygon)  # create lists of x and y values

plt.figure()
plt.plot(xs, ys)
plt.show()  # if you need...
part_two(grid, polygon, main_loop)
