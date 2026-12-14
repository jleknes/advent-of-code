import fileinput, time


def read_input():
    # return a grid of ints
    # there is no separator between the values

    grid = []
    for line in fileinput.input():
        grid.append([int(x) for x in line.strip()])
    return grid


# (dx, dy)
NORTH, WEST, SOUTH, EAST = (0, -1), (-1, 0), (0, 1), (1, 0)
directions = [NORTH, WEST, SOUTH, EAST]
possible_directions = {
    NORTH: [NORTH, WEST, EAST],
    WEST: [NORTH, WEST, SOUTH],
    SOUTH: [WEST, SOUTH, EAST],
    EAST: [NORTH, SOUTH, EAST],
}


def move(x, y, direction):
    dx, dy = direction
    return (x + dx, y + dy, direction)


# Ny teori:
# i stedet for å lagre consecutive moves og retning, lagre begrensning.
# bruk dijkstra i stedet for bfs.
# initialiser alle distanser til 9*manhattan distanse


def part_one(grid):
    x, y = 0, 0
    heat = grid[y][x]
    queue = []
    path_east = {}
    path_east[(x + 1, y)] = EAST
    queue.append((x + 1, y, EAST, 0, 1, path_east))
    path_south = {}
    path_south[(x, y + 1)] = SOUTH
    queue.append((x, y + 1, SOUTH, 0, 1, path_south))
    visited = {}
    min_heat_loss = (len(grid) + len(grid[0])) * 9
    found_count = 0
    aborted = 0
    while queue:
        if len(queue) % 1000 == 0:
            print("kølengde:", len(queue))
            print("størrelse på visited:", len(visited))
            print("min_heat_loss:", min_heat_loss)
            print("found count:", found_count)
            print("aborted:", aborted)
        x, y, current_direction, conscutive_moves, total_heat, path = queue.pop(0)

        if x < 0 or y < 0 or x >= len(grid[0]) or y >= len(grid):
            continue
        total_heat += grid[y][x]
        # early stopping
        if total_heat > min_heat_loss or total_heat > (x + y) * 9:
            aborted += 1
            continue
        if (x, y, current_direction, conscutive_moves) in visited:
            if total_heat < visited[x, y, current_direction, conscutive_moves]:
                visited[x, y, current_direction, conscutive_moves] = total_heat
            else:
                # debug
                found_count += 1
                continue
        else:
            visited[x, y, current_direction, conscutive_moves] = total_heat

        for dir in possible_directions[current_direction]:
            if conscutive_moves < 3:
                new_x, new_y, _ = move(x, y, dir)
                new_path = dict(path)
                new_path[(new_x, new_y)] = dir
                if dir == current_direction:
                    queue.append(
                        (*move(x, y, dir), conscutive_moves + 1, total_heat, new_path)
                    )
                else:
                    queue.append((*move(x, y, dir), 1, total_heat, new_path))

            elif dir != current_direction:
                new_x, new_y, _ = move(x, y, dir)
                new_path = dict(path)
                new_path[(new_x, new_y)] = dir
                queue.append((*move(x, y, dir), 1, total_heat, new_path))

        if x == len(grid[0]) - 1 and y == len(grid) - 1:
            # debug

            min_heat_loss = min(min_heat_loss, total_heat)
            #  print("path_sum:", path_sum(grid, path))
            # print(total_heat)
            # print_path(grid, path)
            # print(visited)
    # print(visited)
    print("størrelse på visited:", len(visited))
    print("part one:", min_heat_loss)
    print("found count:", found_count)
    # print(visited[(len(grid) - 1, len(grid[0]) - 1)])


def path_sum(grid, path):
    sum = 0
    for x, y in path:
        sum += grid[y][x]
    return sum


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


def print_path(grid, path):
    print(path)
    for y, row in enumerate(grid):
        for x, col in enumerate(row):
            if (x, y) in path:
                direction = path[(x, y)]
                if direction == NORTH:
                    print(f"{bcolors.OKBLUE}^{bcolors.ENDC}", end="")
                elif direction == SOUTH:
                    print(f"{bcolors.OKBLUE}v{bcolors.ENDC}", end="")
                elif direction == EAST:
                    print(f"{bcolors.OKBLUE}>{bcolors.ENDC}", end="")
                elif direction == WEST:
                    print(f"{bcolors.OKBLUE}<{bcolors.ENDC}", end="")
                # else:
                # print(f"{bcolors.OKGREEN}X{bcolors.ENDC}", end="")
            else:
                print(col, end="")
        print()


grid = read_input()
print(grid)
start_time = time.time()
part_one(grid)
print(f"--- {(time.time() - start_time)} seconds ---")
