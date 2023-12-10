import fileinput, math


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


# directions as tuples of (dy, dx)
NORTH = (-1, 0)
EAST = (0, 1)
SOUTH = (1, 0)
WEST = (0, -1)


def read_input():
    return [line.strip() for line in fileinput.input()]


def get_next_direction(pipe_type: chr, direction: tuple):
    directions = {
        ("L", WEST): NORTH,
        ("L", SOUTH): EAST,
        ("J", EAST): NORTH,
        ("J", SOUTH): WEST,
        ("F", WEST): SOUTH,
        ("F", NORTH): EAST,
        ("7", EAST): SOUTH,
        ("7", NORTH): WEST,
    }
    if (pipe_type, direction) in directions:
        return directions[(pipe_type, direction)]
    else:
        return direction


def navigate_pipes(grid, start_position: tuple):
    # find first step
    if grid[start_position[0] + EAST[0]][start_position[1] + EAST[1]] in "-J7":
        direction = EAST
    elif grid[start_position[0] + WEST[0]][start_position[1] + WEST[1]] in "-FL":
        direction = WEST
    elif grid[start_position[0] + NORTH[0]][start_position[1] + NORTH[1]] in "|F7":
        direction = NORTH
    elif grid[start_position[0] + SOUTH[0]][start_position[1] + SOUTH[1]] in "|JL":
        direction = SOUTH
    position = (start_position[0] + direction[0], start_position[1] + direction[1])

    polygon = []
    main_loop = set()
    main_loop.add(start_position)
    polygon.append(start_position)
    steps = 0
    while position != start_position:
        main_loop.add(position)
        if grid[position[0]][position[1]] not in "|-":
            polygon.append(position)
        direction = get_next_direction(grid[position[0]][position[1]], direction)
        position = (position[0] + direction[0], position[1] + direction[1])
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
    sum = 0
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            if (y, x) not in main_loop and is_point_inside_polygon((y, x), polygon):
                sum += 1
                dots[(y, x)] = "I"
            else:
                dots[(y, x)] = "O"
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            if grid[y][x] == ".":
                print(f"{bcolors.WARNING}{dots[(y, x)]}{bcolors.ENDC}", end="")
            elif (y, x) in main_loop:
                print(f"{bcolors.OKGREEN}{grid[y][x]}{bcolors.ENDC}", end="")
            else:
                print(f"{grid[y][x]}", end="")
        print()

    print("part two:", sum)


def part_one(grid):
    start_position = next(
        (y, x)
        for y, row in enumerate(grid)
        for x, char in enumerate(row)
        if char == "S"
    )

    steps, polygon, main_loop = navigate_pipes(grid, start_position)
    print("part one:", math.ceil(steps / 2))
    return polygon, main_loop


grid = read_input()
polygon, main_loop = part_one(grid)

part_two(grid, polygon, main_loop)
